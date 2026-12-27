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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 648
  human_in_the_loop: 12
  name: FOLIO Agentic Access
  operation_count: 1281
  slug: folio-agentic-access
  summary_line: 1281 operations · 648 acting · 12 human-in-the-loop
api_count: 101
apis:
- description: 'FOLIO edge-oai-pmh module API, described in RAML (no OpenAPI published for this module). FOLIO is self-hosted: each library deployment exposes these endpoints through its own Okapi/Kong gateway URL.'
  name: FOLIO edge-oai-pmh
  slug: edge-oai-pmh
- description: 'FOLIO edge-orders module API, described in RAML (no OpenAPI published for this module). FOLIO is self-hosted: each library deployment exposes these endpoints through its own Okapi/Kong gateway URL.'
  name: FOLIO edge-orders
  slug: edge-orders
- description: 'FOLIO edge-patron module API, described in RAML (no OpenAPI published for this module). FOLIO is self-hosted: each library deployment exposes these endpoints through its own Okapi/Kong gateway URL.'
  name: FOLIO edge-patron
  slug: edge-patron
- description: 'FOLIO folio-custom-fields module API, described in RAML (no OpenAPI published for this module). Interfaces: custom-fields 3.2. FOLIO is self-hosted: each library deployment exposes these endpoints thr'
  name: FOLIO folio-custom-fields
  slug: folio-custom-fields
- description: 'FOLIO mod-audit module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, acquisition-invoice-events 1.0, acquisition-invoice-line-events 1.0, acquisition-order-eve'
  name: FOLIO mod-audit
  slug: mod-audit
- description: 'FOLIO mod-circulation-storage module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, actual-cost-record-storage 0.9, anonymize-storage-loans 0.1, cancellation-re'
  name: FOLIO mod-circulation-storage
  slug: mod-circulation-storage
- description: 'FOLIO mod-circulation module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, add-info 0.1, allowed-service-points 1.2, change-due-date 0.1, circulation 14.7, cir'
  name: FOLIO mod-circulation
  slug: mod-circulation
- description: 'FOLIO mod-configuration module API, described in RAML (no OpenAPI published for this module). Interfaces: configuration 2.0. FOLIO is self-hosted: each library deployment exposes these endpoints throu'
  name: FOLIO mod-configuration
  slug: mod-configuration
- description: 'FOLIO mod-copycat module API, described in RAML (no OpenAPI published for this module). Interfaces: copycat-imports 1.1, copycat-profiles 1.2. FOLIO is self-hosted: each library deployment exposes the'
  name: FOLIO mod-copycat
  slug: mod-copycat
- description: 'FOLIO mod-courses module API, described in RAML (no OpenAPI published for this module). Interfaces: copyright-status-storage 0.1, course-reserves-storage 0.3, course-storage 0.1, course-type-storage 0'
  name: FOLIO mod-courses
  slug: mod-courses
- description: 'FOLIO mod-data-import module API, described in RAML (no OpenAPI published for this module). Interfaces: data-import 3.2. FOLIO is self-hosted: each library deployment exposes these endpoints through i'
  name: FOLIO mod-data-import
  slug: mod-data-import
- description: 'FOLIO mod-di-converter-storage module API, described in RAML (no OpenAPI published for this module). Interfaces: converter-storage-forms-configs 1.2, data-import-converter-storage 1.5, field-protectio'
  name: FOLIO mod-di-converter-storage
  slug: mod-di-converter-storage
- description: 'FOLIO mod-email module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, email 1.2, email.settings 1.0, smtpConfiguration 0.1. FOLIO is self-hosted: each library d'
  name: FOLIO mod-email
  slug: mod-email
- description: 'FOLIO mod-erm-usage-harvester module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, erm-usage-harvester 2.1. FOLIO is self-hosted: each library deployment expos'
  name: FOLIO mod-erm-usage-harvester
  slug: mod-erm-usage-harvester
- description: 'FOLIO mod-erm-usage module API, described in RAML (no OpenAPI published for this module). Interfaces: aggregator-settings 2.0, counter-reports 5.0, custom-reports 2.0, erm-usage-files 1.0, usage-data-'
  name: FOLIO mod-erm-usage
  slug: mod-erm-usage
- description: 'FOLIO mod-event-config module API, described in RAML (no OpenAPI published for this module). Interfaces: mod-event 2.0. FOLIO is self-hosted: each library deployment exposes these endpoints through it'
  name: FOLIO mod-event-config
  slug: mod-event-config
- description: 'FOLIO mod-feesfines module API, described in RAML (no OpenAPI published for this module). Interfaces: actual-cost-fee-fine 0.3, feefine-reports 2.3, feesfines 19.1. FOLIO is self-hosted: each library '
  name: FOLIO mod-feesfines
  slug: mod-feesfines
- description: 'FOLIO mod-finance-storage module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, finance-storage.budget-expense-classes 2.0, finance-storage.budgets 3.0, finance'
  name: FOLIO mod-finance-storage
  slug: mod-finance-storage
- description: 'FOLIO mod-finance module API, described in RAML (no OpenAPI published for this module). Interfaces: finance.budgets 2.0, finance.exchange-rate 1.0, finance.expense-classes 3.0, finance.finance-data 1.'
  name: FOLIO mod-finance
  slug: mod-finance
- description: 'FOLIO mod-finc-config module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, finc-config-contacts 1.0, finc-config-ezb-credentials 1.0, finc-config-files 1.1, fi'
  name: FOLIO mod-finc-config
  slug: mod-finc-config
- description: 'FOLIO mod-gobi module API, described in RAML (no OpenAPI published for this module). Interfaces: custom-mapping 1.0, gobi 1.12. FOLIO is self-hosted: each library deployment exposes these endpoints th'
  name: FOLIO mod-gobi
  slug: mod-gobi
- description: 'FOLIO mod-idm-connect module API, described in RAML (no OpenAPI published for this module). Interfaces: idm-connect 1.0. FOLIO is self-hosted: each library deployment exposes these endpoints through i'
  name: FOLIO mod-idm-connect
  slug: mod-idm-connect
- description: 'FOLIO mod-inventory-storage module API, described in RAML (no OpenAPI published for this module). Interfaces: alternative-title-types 1.0, async-migration 1.0, bound-with-parts-storage 2.0, call-numbe'
  name: FOLIO mod-inventory-storage
  slug: mod-inventory-storage
- description: 'FOLIO mod-inventory module API, described in RAML (no OpenAPI published for this module). Interfaces: inventory 14.4, inventory-batch 3.0, inventory-config 0.2, inventory-move 0.3, inventory-update-ow'
  name: FOLIO mod-inventory
  slug: mod-inventory
- description: 'FOLIO mod-invoice-storage module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, batch-group-storage.batch-groups 1.0, batch-voucher-storage.batch-voucher-export'
  name: FOLIO mod-invoice-storage
  slug: mod-invoice-storage
- description: 'FOLIO mod-invoice module API, described in RAML (no OpenAPI published for this module). Interfaces: batch-group 1.1, batch-voucher.batch-voucher-exports 1.2, batch-voucher.batch-vouchers 2.0, batch-vo'
  name: FOLIO mod-invoice
  slug: mod-invoice
- description: 'FOLIO mod-kb-ebsco-java module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, eholdings 5.0. FOLIO is self-hosted: each library deployment exposes these endpoin'
  name: FOLIO mod-kb-ebsco-java
  slug: mod-kb-ebsco-java
- description: 'FOLIO mod-login-saml module API, described in RAML (no OpenAPI published for this module). Interfaces: login-saml 2.1. FOLIO is self-hosted: each library deployment exposes these endpoints through its'
  name: FOLIO mod-login-saml
  slug: mod-login-saml
- description: 'FOLIO mod-login module API, described in RAML (no OpenAPI published for this module). Interfaces: login 7.3. FOLIO is self-hosted: each library deployment exposes these endpoints through its own Okapi'
  name: FOLIO mod-login
  slug: mod-login
- description: 'FOLIO mod-notify module API, described in RAML (no OpenAPI published for this module). Interfaces: notify 2.2, patron-notice 1.2. FOLIO is self-hosted: each library deployment exposes these endpoints '
  name: FOLIO mod-notify
  slug: mod-notify
- description: 'FOLIO mod-oai-pmh module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, oai-pmh 3.4. FOLIO is self-hosted: each library deployment exposes these endpoints throu'
  name: FOLIO mod-oai-pmh
  slug: mod-oai-pmh
- description: 'FOLIO mod-orders-storage module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, acquisitions-units-storage.memberships 1.0, acquisitions-units-storage.units 1.1,'
  name: FOLIO mod-orders-storage
  slug: mod-orders-storage
- description: 'FOLIO mod-orders module API, described in RAML (no OpenAPI published for this module). Interfaces: acquisition-methods 1.0, acquisitions-units 1.1, configuration.prefixes 1.2, configuration.reasons-fo'
  name: FOLIO mod-orders
  slug: mod-orders
- description: 'FOLIO mod-organizations-storage module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, organizations-storage.banking-account-types 1.0, organizations-storage.ban'
  name: FOLIO mod-organizations-storage
  slug: mod-organizations-storage
- description: 'FOLIO mod-organizations module API, described in RAML (no OpenAPI published for this module). Interfaces: banking-information 1.0, organizations.organizations 1.2. FOLIO is self-hosted: each library d'
  name: FOLIO mod-organizations
  slug: mod-organizations
- description: 'FOLIO mod-patron-blocks module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, automated-patron-blocks 0.1, patron-block-conditions 0.1, patron-block-limits 0.1,'
  name: FOLIO mod-patron-blocks
  slug: mod-patron-blocks
- description: 'FOLIO mod-patron module API, described in RAML (no OpenAPI published for this module). Interfaces: patron 6.6, patron.settings 1.0. FOLIO is self-hosted: each library deployment exposes these endpoint'
  name: FOLIO mod-patron
  slug: mod-patron
- description: 'FOLIO mod-permissions module API, described in RAML (no OpenAPI published for this module). Interfaces: _tenantPermissions 2.1, permissions 5.8. FOLIO is self-hosted: each library deployment exposes t'
  name: FOLIO mod-permissions
  slug: mod-permissions
- description: 'FOLIO mod-pubsub module API, described in RAML (no OpenAPI published for this module). Interfaces: pubsub-audit 0.1, pubsub-event-types 0.1, pubsub-messaging-modules 0.1, pubsub-publish 0.1, pubsub-pu'
  name: FOLIO mod-pubsub
  slug: mod-pubsub
- description: 'FOLIO mod-reporting module API, described in RAML (no OpenAPI published for this module). Interfaces: ldp-query 1.4. FOLIO is self-hosted: each library deployment exposes these endpoints through its o'
  name: FOLIO mod-reporting
  slug: mod-reporting
- description: 'FOLIO mod-rtac module API, described in RAML (no OpenAPI published for this module). Interfaces: rtac 1.5, rtac-batch 1.2. FOLIO is self-hosted: each library deployment exposes these endpoints through'
  name: FOLIO mod-rtac
  slug: mod-rtac
- description: 'FOLIO mod-sender module API, described in RAML (no OpenAPI published for this module). Interfaces: message-delivery 1.1. FOLIO is self-hosted: each library deployment exposes these endpoints through i'
  name: FOLIO mod-sender
  slug: mod-sender
- description: 'FOLIO mod-source-record-manager module API, described in RAML (no OpenAPI published for this module). Interfaces: mapping-metadata-provider 1.1, mapping-rules-provider 2.0, metadata-provider-job-execu'
  name: FOLIO mod-source-record-manager
  slug: mod-source-record-manager
- description: 'FOLIO mod-source-record-storage module API, described in RAML (no OpenAPI published for this module). Interfaces: source-storage-async-migrations 1.1, source-storage-batch 1.3, source-storage-records '
  name: FOLIO mod-source-record-storage
  slug: mod-source-record-storage
- description: 'FOLIO mod-template-engine module API, described in RAML (no OpenAPI published for this module). Interfaces: template-engine 2.3. FOLIO is self-hosted: each library deployment exposes these endpoints t'
  name: FOLIO mod-template-engine
  slug: mod-template-engine
- description: 'FOLIO mod-user-import module API, described in RAML (no OpenAPI published for this module). Interfaces: user-import 2.2. FOLIO is self-hosted: each library deployment exposes these endpoints through i'
  name: FOLIO mod-user-import
  slug: mod-user-import
- description: 'FOLIO mod-users-bl module API, described in RAML (no OpenAPI published for this module). Interfaces: users-bl 6.1. FOLIO is self-hosted: each library deployment exposes these endpoints through its own'
  name: FOLIO mod-users-bl
  slug: mod-users-bl
- description: 'FOLIO mod-users module API, described in RAML (no OpenAPI published for this module). Interfaces: _timer 1.0, patron-pin 1.0, staging-users 1.2, user-tenants 1.0, users 16.5, users.settings 2.0. FOLIO'
  name: FOLIO mod-users
  slug: mod-users
- description: 'FOLIO okapi module API, described in RAML (no OpenAPI published for this module). FOLIO is self-hosted: each library deployment exposes these endpoints through its own Okapi/Kong gateway URL.'
  name: FOLIO okapi
  slug: okapi
- description: 'FOLIO raml-module-builder module API, described in RAML (no OpenAPI published for this module). FOLIO is self-hosted: each library deployment exposes these endpoints through its own Okapi/Kong gateway'
  name: FOLIO raml-module-builder
  slug: raml-module-builder
- description: 'FOLIO raml module API, described in RAML (no OpenAPI published for this module). FOLIO is self-hosted: each library deployment exposes these endpoints through its own Okapi/Kong gateway URL.'
  name: FOLIO raml
  slug: raml
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Access Control API from FOLIO — 23 operation(s) for access control.
  name: FOLIO Access Control API
  phrasing_intents:
  - id: postLicenseClaim
    intent: Claim a license with access policies
    question: How do I claim a license and attach access policies to it?
  - id: getLicensePolicies
    intent: Get a license's access policies
    question: What access policies apply to a given license?
  - id: getLicenseCanRead
    intent: Check if I can read a license
    question: Can the current user read this license?
  - id: getLicenseCanUpdate
    intent: Check if I can update a license
    question: Can the current user edit this license?
  - id: getLicenseCanDelete
    intent: Check if I can delete a license
    question: Can the current user delete this license?
  - id: getLicenseCanApplyPolicies
    intent: Check if I can apply policies to a license
    question: Can the current user apply access policies to a license?
  - id: getLicenseCanCreate
    intent: Check whether I can create license records
    question: Can I create new licenses as the current user?
  - id: postAmendmentClaim
    intent: Claim an amendment with access policies
    question: How do I claim an amendment and attach access policies to it?
  phrasing_ops: 23
  slug: folio-access-control-api
- baseURL: /remote-storage/
  baseurl_source: spec
  description: The Accessions API from FOLIO — 3 operation(s) for accessions.
  name: FOLIO Accessions API
  phrasing_intents:
  - id: postAccession
    intent: Start a remote storage accession
    question: How do I start an accession from a remote storage?
  - id: getAccessions
    intent: List accession queue records
    question: Which items are waiting in the remote storage accession queue?
  - id: setAccessionedById
    intent: Mark an accession queue record as accessioned
    question: How do I record the accession date for a queue record by its id?
  - id: setAccessionedByBarcode
    intent: Mark an item's accession by barcode
    question: How do I record the accession date for an item by its barcode?
  phrasing_ops: 4
  slug: folio-accessions-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The action-controller API from FOLIO — 1 operation(s) for action-controller.
  name: FOLIO Action Controller API
  phrasing_intents:
  - id: getActions
    intent: List actions for a tenant
    question: What actions are available for a given tenant?
  phrasing_ops: 1
  slug: folio-action-controller-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: Monitor and interact
  name: FOLIO Actuator API
  phrasing_intents:
  - id: links
    intent: Get the admin actuator root
    question: Where is the root of the admin actuator?
  - id: info
    intent: Get application info from the actuator
    question: What application version and details does the actuator return?
  - id: health
    intent: Check admin health
    question: Is the admin service up?
  - id: health-path
    intent: Check admin health for a path
    question: Can I check admin health for a specific path?
  phrasing_ops: 4
  slug: folio-actuator-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Admin API from FOLIO — 12 operation(s) for admin.
  name: FOLIO Admin API
  phrasing_intents:
  - id: getAdminLoadPackage
    intent: Upload and upsert an ERM package file
    question: How do I load a package JSON file into the ERM system without going through the harvest pipeline?
  - id: getAdminTriggerCacheUpdate
    intent: Update the remote KB package cache
    question: How do I force an update of the remote knowledge base package cache?
  - id: postAdminPullPackage
    intent: Queue a one-time OAI-PMH harvest of a package
    question: How do I queue a one-time harvest of an enabled package from its OAI-PMH source?
  - id: getAdminTriggerSync
    intent: Trigger a remote KB harvest sync
    question: How do I kick off a remote knowledge base harvest sync?
  - id: getAdminTriggerActivationUpdate
    intent: Update the remote KB activation cache
    question: How do I refresh the remote KB activation cache?
  - id: getAdminTriggerHousekeeping
    intent: Run ERM housekeeping
    question: How do I run ERM housekeeping manually?
  - id: getAdminTriggerEntitlementLogUpdate
    intent: Update the entitlement log
    question: How do I refresh the entitlement log?
  - id: getAdminTriggerDocMigration
    intent: Migrate uploaded documents to object storage
    question: How do I move uploaded license documents from Postgres to object storage?
  phrasing_ops: 12
  slug: folio-admin-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The agency-mappings API from FOLIO — 1 operation(s) for agency-mappings.
  name: FOLIO Agency Mappings API
  phrasing_intents:
  - id: getAgencyMappingsByServerId
    intent: List INN-Reach agency mappings
    question: Which FOLIO locations map to INN-Reach agencies on a central server?
  - id: putAgencyMappings
    intent: Map INN-Reach agencies to FOLIO locations
    question: How do I map an INN-Reach agency to a FOLIO location on a central server?
  phrasing_ops: 2
  slug: folio-agency-mappings-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Agreements API from FOLIO — 20 operation(s) for agreements.
  name: FOLIO Agreements API
  phrasing_intents:
  - id: getAgreements
    intent: List subscription agreements
    question: Which subscription agreements are on file for our library?
  - id: postSA
    intent: Create a subscription agreement
    question: How do I add a new subscription agreement for a journal package?
  - id: getAgreement
    intent: Get a subscription agreement
    question: What are the dates and status of one subscription agreement?
  - id: putAgreement
    intent: Update a subscription agreement
    question: How do I change the end date of an existing subscription agreement?
  - id: deleteAgreement
    intent: Delete a subscription agreement
    question: How do I remove a subscription agreement we no longer hold?
  - id: getAgreementResourcesDefault
    intent: List all resources in an agreement's KB
    question: Which packages and journals are included in an agreement's knowledge base?
  - id: getAgreementResourcesAll
    intent: List all KB resources in an agreement
    question: Can I get the full list of knowledge base resources for an agreement?
  - id: getAgreementResourcesCurrent
    intent: List current KB resources in an agreement
    question: Which knowledge base resources are active on an agreement right now?
  phrasing_ops: 23
  slug: folio-agreements-api
- description: The allowedServicePoints API from FOLIO — 1 operation(s) for allowedservicepoints.
  name: FOLIO Allowed Service Points API
  phrasing_intents:
  - id: getAllowedServicePoints
    intent: Get allowed service points for an operation
    question: Which service points can a patron group use for a given operation?
  phrasing_ops: 1
  slug: folio-allowedservicepoints-api
- baseURL: /inventory
  baseurl_source: spec
  description: The alternativeTitleTypes API from FOLIO — 1 operation(s) for alternativetitletypes.
  name: FOLIO Alternative Title Types API
  phrasing_intents:
  - id: getAlternativeTitleTypes
    intent: List alternative title types
    question: What alternative title types exist for inventory?
  phrasing_ops: 1
  slug: folio-alternativetitletypes-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Amendments API from FOLIO — 3 operation(s) for amendments.
  name: FOLIO Amendments API
  phrasing_intents:
  - id: getAmendments
    intent: List license amendments
    question: Which amendments have been recorded for a license?
  - id: postAmendment
    intent: Create a license amendment
    question: How do I record a new amendment to a license?
  - id: getAmendment
    intent: Get a license amendment
    question: What are the details of one amendment?
  - id: putAmendment
    intent: Update a license amendment
    question: Can I change the end date of an existing amendment?
  - id: deleteAmendment
    intent: Delete a license amendment
    question: Can I delete an amendment I recorded by mistake?
  - id: postAmendmentClone
    intent: Clone a license amendment
    question: Can I duplicate an amendment with its documents and dates?
  phrasing_ops: 6
  slug: folio-amendments-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The application-discovery API from FOLIO — 2 operation(s) for application-discovery.
  name: FOLIO Application Discovery API
  phrasing_intents:
  - id: searchApplicationsDiscovery
    intent: Search applications by discovery query
    question: Which applications match a CQL query in the discovery catalog?
  - id: getDiscovery
    intent: Get module discovery info for an application
    question: What modules does a particular application expose?
  phrasing_ops: 2
  slug: folio-application-discovery-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The applications API from FOLIO — 6 operation(s) for applications.
  name: FOLIO Applications API
  phrasing_intents:
  - id: registerApplication
    intent: Register a new application
    question: How do I register a new application with its modules?
  - id: getApplicationsByQuery
    intent: List registered applications
    question: Which applications are registered in my application manager?
  - id: cleanupApplications
    intent: Clean up unused application descriptors
    question: How do I remove stale application descriptors?
  - id: getApplicationById
    intent: Get a registered application
    question: What modules and dependencies does a registered application have?
  - id: deregisterApplicationById
    intent: Deregister an application
    question: How do I delete an application I no longer use?
  - id: validateApplicationDescriptor
    intent: Validate an application descriptor
    question: How do I check an application descriptor before registering it?
  - id: validateModulesInterfaceIntegrity
    intent: Check module interface integrity
    question: How do I verify that module interfaces are consistent across applications?
  - id: validateDescriptorsDependenciesIntegrity
    intent: Check application descriptor dependencies
    question: How do I check that application descriptors depend on each other correctly?
  phrasing_ops: 8
  slug: folio-applications-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The auth-user API from FOLIO — 1 operation(s) for auth-user.
  name: FOLIO Auth User API
  phrasing_intents:
  - id: checkIfExistsAuthUserById
    intent: Check whether a user has an auth user
    question: Does a user have an auth user record in Keycloak?
  - id: createAuthUser
    intent: Create an auth user for a user
    question: How do I create an auth user for a user?
  phrasing_ops: 2
  slug: folio-auth-user-api
- baseURL: /innreach/
  baseurl_source: spec
  description: The authentication API from FOLIO — 2 operation(s) for authentication.
  name: FOLIO Authentication API
  phrasing_intents:
  - id: getToken
    intent: Get a JWT token for the API
    question: How do I get a JWT access token for the Folio API?
  - id: authenticateLocalServerKeySecret
    intent: Authenticate a local server key and secret
    question: How do I authenticate my local server's key and secret?
  phrasing_ops: 2
  slug: folio-authentication-api
- baseURL: /inventory
  baseurl_source: spec
  description: The authorities API from FOLIO — 1 operation(s) for authorities.
  name: FOLIO Authorities API
  phrasing_intents:
  - id: getAuthority
    intent: Get an authority record
    question: How do I fetch a single authority record by its ID?
  phrasing_ops: 1
  slug: folio-authorities-api
- description: The authority API from FOLIO — 1 operation(s) for authority.
  name: FOLIO Authority API
  phrasing_intents:
  - id: authority-assignment-check
    intent: Check whether an authority can be assigned
    question: Can this MARC record be assigned to a person or corporate name?
  phrasing_ops: 1
  slug: folio-authority-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The authority-heading-type API from FOLIO — 1 operation(s) for authority-heading-type.
  name: FOLIO Authority Heading Type API
  phrasing_intents:
  - id: retrieveAuthorityHeadingTypes
    intent: List authority heading types
    question: What heading types are used for authority records?
  phrasing_ops: 1
  slug: folio-authority-heading-type-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The authority-identifier-type API from FOLIO — 1 operation(s) for authority-identifier-type.
  name: FOLIO Authority Identifier Type API
  phrasing_intents:
  - id: retrieveAuthorityIdentifierTypes
    intent: List authority identifier types
    question: What authority identifier types are available for linking authorities?
  phrasing_ops: 1
  slug: folio-authority-identifier-type-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The authority-note-type API from FOLIO — 2 operation(s) for authority-note-type.
  name: FOLIO Authority Note Type API
  phrasing_intents:
  - id: retrieveAuthorityNoteTypes
    intent: List authority note types
    question: What authority note types are defined in FOLIO?
  - id: createAuthorityNoteType
    intent: Create an authority note type
    question: How do I add a new authority note type for controlled vocabulary notes?
  - id: deleteAuthorityNoteType
    intent: Delete an authority note type
    question: How do I remove an authority note type?
  - id: getAuthorityNoteType
    intent: Get an authority note type
    question: What name and source does a given authority note type have?
  - id: updateAuthorityNoteType
    intent: Update an authority note type
    question: How do I rename an existing authority note type?
  phrasing_ops: 5
  slug: folio-authority-note-type-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The authority-source-file API from FOLIO — 3 operation(s) for authority-source-file.
  name: FOLIO Authority Source File API
  phrasing_intents:
  - id: retrieveAuthoritySourceFiles
    intent: List authority source files
    question: Which authority source files are configured in Folio?
  - id: createAuthoritySourceFile
    intent: Create an authority source file
    question: How do I add a new authority source file for MARC authority records?
  - id: deleteAuthoritySourceFile
    intent: Delete an authority source file
    question: How do I remove an authority source file?
  - id: getAuthoritySourceFile
    intent: Get an authority source file
    question: What code and base URL does a given authority source file use?
  - id: patchAuthoritySourceFile
    intent: Rename or update an authority source file
    question: Can I change the base URL of an authority source file?
  - id: newAuthoritySourceFileNextHrid
    intent: Get the next HRID for an authority source file
    question: What is the next HRID available for an authority source file?
  phrasing_ops: 6
  slug: folio-authority-source-file-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The authority-storage API from FOLIO — 3 operation(s) for authority-storage.
  name: FOLIO Authority Storage API
  phrasing_intents:
  - id: retrieveAuthorities
    intent: List authority records
    question: Which authority records have been deleted?
  - id: createAuthority
    intent: Create an authority record
    question: How do I create a new authority record from a MARC record?
  - id: createAuthorityBulk
    intent: Import authority records from a file
    question: Can I bulk import authority records from a file?
  - id: deleteAuthority
    intent: Delete an authority record
    question: How do I delete an authority record?
  - id: getAuthority
    intent: Get an authority record
    question: How do I look up one authority record by its UUID?
  - id: updateAuthority
    intent: Update an authority record
    question: How do I change the personal name on an existing authority record?
  phrasing_ops: 6
  slug: folio-authority-storage-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The authority-storage-reindex API from FOLIO — 2 operation(s) for authority-storage-reindex.
  name: FOLIO Authority Storage Reindex API
  phrasing_intents:
  - id: getReindexJobs
    intent: List authority storage reindex jobs
    question: Which authority storage reindex jobs are running?
  - id: submitReindexJob
    intent: Submit an authority storage reindex job
    question: How do I kick off a reindex of authority storage?
  - id: deleteReindexJob
    intent: Delete an authority storage reindex job
    question: Can I cancel an authority storage reindex job?
  - id: getReindexJob
    intent: Get an authority storage reindex job
    question: What is the status of a specific authority reindex job?
  phrasing_ops: 4
  slug: folio-authority-storage-reindex-api
- baseURL: /inventory
  baseurl_source: spec
  description: The authoritySourceRecords API from FOLIO — 1 operation(s) for authoritysourcerecords.
  name: FOLIO Authority Source Records API
  phrasing_intents:
  - id: getAuthoritySourceRecords
    intent: Get an authority source record
    question: How do I look up an authority source record by its ID?
  phrasing_ops: 1
  slug: folio-authoritysourcerecords-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: Stub implementation for `authtoken` and `authtoken2` interfaces.
  name: FOLIO Authtoken API
  phrasing_intents:
  - id: token-legacy
    intent: Get a legacy non-expiring access token
    question: Can I still get a non-expiring legacy access token?
  - id: token-sign-legacy
    intent: Get a legacy expiring refresh token
    question: Can I still get a legacy expiring refresh token?
  - id: token-sign
    intent: Get a signed expiring access and refresh token
    question: How long do the access and refresh tokens last?
  - id: token-refresh
    intent: Refresh an access token with a refresh token
    question: How do I get a new access token using my refresh token?
  - id: token-invalidate
    intent: Invalidate a single refresh token
    question: Can I invalidate just one refresh token?
  - id: token-invalidate-all
    intent: Invalidate all tokens for a user
    question: Can I revoke every token a user has?
  phrasing_ops: 6
  slug: folio-authtoken-api
- description: The Base Url API from FOLIO — 1 operation(s) for base url.
  name: FOLIO Base Url API
  phrasing_intents:
  - id: getBaseUrl
    intent: Get the front-end base URL
    question: What front-end base URL is configured for my tenant?
  - id: setBaseUrl
    intent: Set the front-end base URL
    question: How do I change the front-end base URL?
  phrasing_ops: 2
  slug: folio-base-url-api
- description: The batchJob API from FOLIO — 4 operation(s) for batchjob.
  name: FOLIO Batch Job API
  phrasing_intents:
  - id: fullReindex
    intent: Reindex every resource in the database
    question: Is there a way to rebuild the index for all resources regardless of their current state?
  - id: incrementalReindex
    intent: Start an incremental reindex
    question: How do I reindex only resources that have never been indexed?
  - id: graphCleaning
    intent: Clean orphaned nodes from the graph
    question: How do I clean up orphaned nodes in the linked-data graph?
  - id: getBatchJobStatus
    intent: Check a linked-data batch job's status
    question: Has my linked-data batch job finished?
  phrasing_ops: 4
  slug: folio-batchjob-api
- baseURL: /erm/
  baseurl_source: spec
  description: The batchLicenseTerms API from FOLIO — 1 operation(s) for batchlicenseterms.
  name: FOLIO Batch License Terms API
  phrasing_intents:
  - id: batchLicenseTerms
    intent: Look up license terms for packages
    question: Can I fetch license terms for several packages in one request?
  phrasing_ops: 1
  slug: folio-batchlicenseterms-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The bib-info-d2ir API from FOLIO — 1 operation(s) for bib-info-d2ir.
  name: FOLIO Bib Info D2ir API
  phrasing_intents:
  - id: getBibRecord
    intent: Get a contributed bib record
    question: How do I fetch a bibliographic record contributed to a central server?
  phrasing_ops: 1
  slug: folio-bib-info-d2ir-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides endpoints to browse records (e.g., instances, authorities) in alphabetical order by a specific field, such as call number, classification number, subject, or contributor.
  name: FOLIO Browse API
  phrasing_intents:
  - id: browseInstancesByCallNumber
    intent: Browse instance call numbers
    question: How do I browse library items by call number?
  - id: browseInstancesByClassificationNumber
    intent: Browse instance classification numbers
    question: How do I browse items by classification number?
  - id: browseInstancesBySubject
    intent: Browse instances by subject
    question: How do I find items on a given subject?
  - id: browseInstancesByContributor
    intent: Browse instances by contributor
    question: How do I find items by author or contributor?
  - id: browseAuthorities
    intent: Browse authority headings
    question: How do I browse authority headings like names or subjects?
  phrasing_ops: 5
  slug: folio-browse-api
- description: The Bulk Operations API from FOLIO — 17 operation(s) for bulk operations.
  name: FOLIO Bulk Operations API
  phrasing_intents:
  - id: uploadCsvFile
    intent: Upload a CSV of identifiers for bulk edits
    question: How do I bulk edit items by barcode or UUID using a CSV file?
  - id: triggerBulkEditByQuery
    intent: Bulk edit entities matching a query
    question: Can I bulk edit all items matching a FOLIO query?
  - id: postContentUpdates
    intent: Apply content updates to a bulk operation
    question: How do I save the content changes I made to a bulk operation?
  - id: postMarcContentUpdates
    intent: Apply MARC content updates to a bulk operation
    question: Can I upload MARC field changes for a bulk operation?
  - id: getPreviewByOperationId
    intent: Preview a bulk operation's changes
    question: What changes will a bulk operation make before I start it?
  - id: startBulkOperation
    intent: Start a bulk operation
    question: How do I kick off a bulk operation I've prepared?
  - id: getErrorsPreviewByOperationId
    intent: Preview errors in a bulk operation
    question: Which records failed in a bulk operation's preview?
  - id: getBulkOperationCollection
    intent: List bulk operations
    question: Which bulk operations have I run?
  phrasing_ops: 19
  slug: folio-bulk-operations-api
- baseURL: /
  baseurl_source: spec
  description: The Calendar API from FOLIO — 4 operation(s) for calendar.
  name: FOLIO Calendar API
  phrasing_intents:
  - id: searchCalendars
    intent: Search opening calendars
    question: Which opening calendars exist for a service point?
  - id: createCalendar
    intent: Create an opening calendar
    question: How do I create a calendar of opening hours for a service point?
  - id: deleteCalendars
    intent: Delete several calendars at once
    question: Can I delete multiple calendars in one request?
  - id: getCalendar
    intent: Get a calendar's hours
    question: What normal hours and exceptions does a calendar have?
  - id: updateCalendar
    intent: Replace a calendar's hours
    question: How do I change the normal hours or exceptions on an existing calendar?
  - id: deleteCalendar
    intent: Delete a calendar
    question: How do I delete one opening calendar?
  - id: getSurroundingOpenings
    intent: Find openings near a date
    question: When is the next opening day for a service point?
  - id: getAllOpenings
    intent: Get opening days for a range
    question: What are the opening days for a service point between two dates?
  phrasing_ops: 8
  slug: folio-calendar-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The capability API from FOLIO — 3 operation(s) for capability.
  name: FOLIO Capability API
  phrasing_intents:
  - id: findCapabilities
    intent: Find capabilities matching a query
    question: Which capabilities match a search term?
  - id: getCapabilityById
    intent: Get a capability by ID
    question: What does a single capability contain?
  - id: findCapabilitiesByCapabilitySetId
    intent: List capabilities of a capability set
    question: Which capabilities belong to a capability set?
  phrasing_ops: 3
  slug: folio-capability-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The capability-set API from FOLIO — 2 operation(s) for capability-set.
  name: FOLIO Capability Set API
  phrasing_intents:
  - id: findCapabilitySets
    intent: Find capability sets
    question: Which capability sets exist in the system?
  - id: getCapabilitySetById
    intent: Get a capability set
    question: How do I look up one capability set by its ID?
  phrasing_ops: 2
  slug: folio-capability-set-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The central-patron-type-mappings API from FOLIO — 1 operation(s) for central-patron-type-mappings.
  name: FOLIO Central Patron Type Mappings API
  phrasing_intents:
  - id: getCentralPatronTypeMappings
    intent: List central patron type mappings
    question: Which patron type mappings are configured for a central server?
  - id: updateCentralPatronTypeMappings
    intent: Update central patron type mappings
    question: How do I change the patron type mappings on a central server?
  phrasing_ops: 2
  slug: folio-central-patron-type-mappings-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The central-server-configuration API from FOLIO — 3 operation(s) for central-server-configuration.
  name: FOLIO Central Server Configuration API
  phrasing_intents:
  - id: getCentralServerAgencies
    intent: List agencies available from central servers
    question: Which agencies can I check out to from my central servers?
  - id: getCentralServerItemTypes
    intent: List item types available from central servers
    question: What item types can I check out from my central servers?
  - id: getCentralServerPatronTypes
    intent: List patron types available from central servers
    question: Which patron types can I use for checkouts from central servers?
  phrasing_ops: 3
  slug: folio-central-server-configuration-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The central-servers API from FOLIO — 2 operation(s) for central-servers.
  name: FOLIO Central Servers API
  phrasing_intents:
  - id: postCentralServer
    intent: Add a central server
    question: How do I register a new central server for INN-Reach?
  - id: getCentralServers
    intent: List central servers
    question: Which central servers are configured for INN-Reach?
  - id: getCentralServerById
    intent: Get a central server
    question: What details are stored for one central server?
  - id: updateCentralServer
    intent: Update a central server
    question: How do I change the address of an existing central server?
  - id: deleteCentralServer
    intent: Delete a central server
    question: How do I remove a central server from INN-Reach?
  phrasing_ops: 5
  slug: folio-central-servers-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Charges API from FOLIO — 2 operation(s) for charges.
  name: FOLIO Charges API
  phrasing_intents:
  - id: getCharges
    intent: List open access charges
    question: Which open access charges have been recorded for my tenant?
  - id: postCharge
    intent: Create an open access charge
    question: How do I record an open access charge for a payment period?
  - id: getCharge
    intent: Get an open access charge
    question: What amount and status does a specific OA charge have?
  - id: putCharge
    intent: Update an open access charge
    question: How do I change the amount or status of an existing OA charge?
  - id: deleteCharge
    intent: Delete an open access charge
    question: How do I remove an open access charge?
  phrasing_ops: 5
  slug: folio-charges-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Checklist Items API from FOLIO — 2 operation(s) for checklist items.
  name: FOLIO Checklist Items API
  phrasing_intents:
  - id: getChecklistItemDefinitions
    intent: List open access checklist items
    question: What checklist items are available for open access workflows?
  - id: postChecklistItemDefinition
    intent: Create an open access checklist item
    question: How do I add a new checklist item for open access workflows?
  - id: getChecklistItemDefinition
    intent: Get an open access checklist item
    question: What label and weight does a specific checklist item have?
  - id: putChecklistItemDefinition
    intent: Update an open access checklist item
    question: How do I change the label of an existing checklist item?
  - id: deleteChecklistItemDefinition
    intent: Delete an open access checklist item
    question: How do I remove a checklist item from open access workflows?
  phrasing_ops: 5
  slug: folio-checklist-items-api
- description: The Circulation Bff API from FOLIO — 3 operation(s) for circulation bff.
  name: FOLIO Circulation Bff API
  phrasing_intents:
  - id: createRequest
    intent: Place a hold or recall on a library item
    question: How do I put a book on hold for a patron?
  - id: checkInByBarcode
    intent: Check an item back in by barcode
    question: How do I check a book back in by its barcode?
  - id: checkOutByBarcode
    intent: Check an item out to a patron by barcode
    question: How do I lend a book out to a patron by barcode?
  phrasing_ops: 3
  slug: folio-circulation-bff-api
- description: The Circulation Item API from FOLIO — 2 operation(s) for circulation item.
  name: FOLIO Circulation Item API
  phrasing_intents:
  - id: getCirculationItemsByQuery
    intent: Search circulation items
    question: How do I find library items matching a CQL search?
  - id: createCirculationItem
    intent: Add a circulation item
    question: How do I add a new item to the circulation system?
  - id: retrieveCirculationItemById
    intent: Get a circulation item
    question: What status and barcode does one library item have?
  - id: updateCirculationItem
    intent: Update a circulation item
    question: Can I change the barcode or lending library of an item?
  phrasing_ops: 4
  slug: folio-circulation-item-api
- description: The claimItemReturned API from FOLIO — 1 operation(s) for claimitemreturned.
  name: FOLIO Claim Item Returned API
  phrasing_intents:
  - id: claimItemReturned
    intent: Claim an item as returned
    question: How do I mark a loan item as returned?
  phrasing_ops: 1
  slug: folio-claimitemreturned-api
- baseURL: /inventory
  baseurl_source: spec
  description: The classificationTypes API from FOLIO — 1 operation(s) for classificationtypes.
  name: FOLIO Classification Types API
  phrasing_intents:
  - id: getClassificationTypes
    intent: List inventory classification types
    question: What classification types exist for inventory items?
  phrasing_ops: 1
  slug: folio-classificationtypes-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Clean Up Files API from FOLIO — 1 operation(s) for clean up files.
  name: FOLIO Clean Up Files API
  phrasing_intents:
  - id: postCleanUpFiles
    intent: Clean up file definitions and generated files
    question: How do I start the clean up of file definitions and their generated files?
  phrasing_ops: 1
  slug: folio-clean-up-files-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides endpoints to configure search and browse features, such as enabling/disabling specific features or managing language settings.
  name: FOLIO Config API
  phrasing_intents:
  - id: getAllLanguageConfigs
    intent: List supported search languages
    question: Which languages are supported for search analyzers?
  - id: createLanguageConfig
    intent: Add a language for search analyzers
    question: How do I add a new language so it can be used in search analyzers?
  - id: deleteLanguageConfig
    intent: Remove a supported language
    question: How do I stop a language from being supported in search?
  - id: updateLanguageConfig
    intent: Update a language configuration
    question: How do I change the analyzer settings for an existing language?
  - id: getAllFeatures
    intent: List enabled search features
    question: Which optional search features are enabled for my tenant?
  - id: saveFeatureConfiguration
    intent: Enable or disable a search feature
    question: How do I turn on an optional search feature?
  - id: deleteFeatureConfigurationById
    intent: Delete a search feature configuration
    question: How do I remove a feature configuration I no longer need?
  - id: updateFeatureConfiguration
    intent: Change a search feature's setting
    question: How do I change the enabled state of an existing feature?
  phrasing_ops: 10
  slug: folio-config-api
- baseURL: /data-export-spring/
  baseurl_source: spec
  description: The Configs API from FOLIO — 2 operation(s) for configs.
  name: FOLIO Configs API
  phrasing_intents:
  - id: getExportConfigs
    intent: List data export configurations
    question: Which data export configurations are set up for my tenant?
  - id: postExportConfig
    intent: Create a data export configuration
    question: How do I schedule a recurring export of data for my tenant?
  - id: getConfigById
    intent: Get a data export configuration
    question: What type and schedule does one export configuration have?
  - id: putExportConfig
    intent: Update a data export configuration
    question: How do I change the schedule of an existing export configuration?
  - id: deleteExportConfigById
    intent: Delete a data export configuration
    question: How do I remove a data export configuration?
  phrasing_ops: 5
  slug: folio-configs-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Configuration API from FOLIO — 1 operation(s) for configuration.
  name: FOLIO Configuration API
  phrasing_intents:
  - id: postDataExportConfiguration
    intent: Add a data export configuration value
    question: How do I add a new configuration value for data exports?
  - id: getConfiguration
    intent: Get the Mosaic configuration
    question: What Mosaic configuration is currently set?
  - id: updateConfiguration
    intent: Update the Mosaic configuration
    question: How do I change the default template used for Mosaic?
  phrasing_ops: 3
  slug: folio-configuration-api
- baseURL: /remote-storage/
  baseurl_source: spec
  description: The Configurations API from FOLIO — 2 operation(s) for configurations.
  name: FOLIO Configurations API
  phrasing_intents:
  - id: getConfigurations
    intent: List remote storage configurations
    question: Which remote storage configurations are set up for accessioning?
  - id: postConfiguration
    intent: Add a remote storage configuration
    question: How do I add a new remote storage configuration?
  - id: getConfigurationById
    intent: Get a remote storage configuration
    question: What URL and status URL are set on a remote storage configuration?
  - id: putConfiguration
    intent: Update a remote storage configuration
    question: How do I change the URL of an existing remote storage configuration?
  - id: deleteConfigurationById
    intent: Delete a remote storage configuration
    question: How do I remove a remote storage configuration?
  phrasing_ops: 5
  slug: folio-configurations-api
- description: The confirmMediatedRequests API from FOLIO — 1 operation(s) for confirmmediatedrequests.
  name: FOLIO Confirm Mediated Requests API
  phrasing_intents:
  - id: saveAndConfirmMediatedRequest
    intent: Confirm a mediated request
    question: How do I confirm a mediated request placed by a patron?
  phrasing_ops: 1
  slug: folio-confirmmediatedrequests-api
- description: The Consortia API from FOLIO — 2 operation(s) for consortia.
  name: FOLIO Consortia API
  phrasing_intents:
  - id: getConsortiumCollection
    intent: List consortia
    question: Which consortia are set up in Folio?
  - id: saveConsortium
    intent: Create a consortium
    question: How do I create a new consortium?
  - id: getConsortium
    intent: Get a consortium
    question: What is the name of a consortium?
  - id: updateConsortium
    intent: Rename a consortium
    question: Can I rename an existing consortium?
  phrasing_ops: 4
  slug: folio-consortia-api
- description: The Consortia Configuration API from FOLIO — 1 operation(s) for consortia configuration.
  name: FOLIO Consortia Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the consortia configuration
    question: What consortia configuration is currently saved?
  - id: saveConfiguration
    intent: Save the consortia configuration
    question: How do I set the central tenant ID for consortia?
  - id: deleteConfiguration
    intent: Delete the consortia configuration
    question: How do I remove the consortia configuration?
  phrasing_ops: 3
  slug: folio-consortia-configuration-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Contacts API from FOLIO — 2 operation(s) for contacts.
  name: FOLIO Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List internal license contacts
    question: Which internal contacts are set up for license management?
  - id: getContact
    intent: Get one internal license contact
    question: What are the details of a specific internal license contact?
  phrasing_ops: 2
  slug: folio-contacts-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The contribution-criteria API from FOLIO — 1 operation(s) for contribution-criteria.
  name: FOLIO Contribution Criteria API
  phrasing_intents:
  - id: getCriteriaByServerId
    intent: Get a central server's contribution criteria
    question: Which statistical codes are excluded from contribution for a central server?
  - id: postContributionCriteria
    intent: Create contribution criteria for a central server
    question: How do I define which statistical codes a central server contributes as system-owned?
  - id: deleteCriteria
    intent: Delete a central server's contribution criteria
    question: How do I remove the contribution criteria from a central server?
  - id: updateCriteria
    intent: Update a central server's contribution criteria
    question: How do I change the statistical codes a central server excludes from contribution?
  phrasing_ops: 4
  slug: folio-contribution-criteria-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The contributions API from FOLIO — 3 operation(s) for contributions.
  name: FOLIO Contributions API
  phrasing_intents:
  - id: getCurrentContributionByServerId
    intent: Get a central server's current contribution
    question: What is the current INN-Reach contribution for a central server?
  - id: cancelCurrentContributionByServerId
    intent: Cancel a central server's current contribution
    question: How do I cancel the current contribution of a central server?
  - id: getContributionHistoryByServerId
    intent: List a central server's contribution history
    question: What contributions has a central server made over time?
  - id: startInitialContribution
    intent: Start the initial contribution process
    question: How do I begin the initial contribution process for a central server?
  phrasing_ops: 4
  slug: folio-contributions-api
- baseURL: /inventory
  baseurl_source: spec
  description: The contributorNameTypes API from FOLIO — 1 operation(s) for contributornametypes.
  name: FOLIO Contributor Name Types API
  phrasing_intents:
  - id: getContributorNameTypes
    intent: List contributor name types
    question: What contributor name types are available for inventory?
  phrasing_ops: 1
  slug: folio-contributornametypes-api
- baseURL: /inventory
  baseurl_source: spec
  description: The contributorTypes API from FOLIO — 1 operation(s) for contributortypes.
  name: FOLIO Contributor Types API
  phrasing_intents:
  - id: getContributorTypes
    intent: List inventory contributor types
    question: What kinds of contributors can be assigned to inventory items?
  phrasing_ops: 1
  slug: folio-contributortypes-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Correspondence API from FOLIO — 2 operation(s) for correspondence.
  name: FOLIO Correspondence API
  phrasing_intents:
  - id: getCorrespondences
    intent: List correspondence records
    question: How do I list correspondence records for an open access account?
  - id: postCorrespondence
    intent: Create a correspondence record
    question: How do I record a correspondence with an author about an open access deposit?
  - id: getCorrespondence
    intent: Get a correspondence record
    question: How do I read one correspondence record by id?
  - id: putCorrespondence
    intent: Update a correspondence record
    question: How do I change the content of an existing correspondence record?
  - id: deleteCorrespondence
    intent: Delete a correspondence record
    question: How do I delete a correspondence record?
  phrasing_ops: 5
  slug: folio-correspondence-api
- baseURL: /courses/
  baseurl_source: spec
  description: The Courses API from FOLIO — 5 operation(s) for courses.
  name: FOLIO Courses API
  phrasing_intents:
  - id: getCoursesByQuery
    intent: Search courses by keyword
    question: How do I find courses by keyword in Folio?
  - id: getReservesByQuery
    intent: Search course reserves by keyword
    question: How do I find course reserves by keyword?
  - id: getDepartments
    intent: List course departments
    question: Which departments offer courses?
  - id: getInstructors
    intent: List course instructors
    question: Who teaches the courses?
  - id: getReservesByInstanceId
    intent: List reserves for a course instance
    question: What course reserves are on a course listing?
  phrasing_ops: 5
  slug: folio-courses-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The credentials API from FOLIO — 3 operation(s) for credentials.
  name: FOLIO Credentials API
  phrasing_intents:
  - id: updateCredentials
    intent: Change a user's password
    question: How do I let a user change their own password?
  - id: createCredentials
    intent: Add a new login for a user
    question: How do I add a local password login for a user?
  - id: deleteCredentials
    intent: Delete a user's credentials
    question: How do I remove a user's local password login?
  - id: checkCredentialsExistence
    intent: Check whether a user has local credentials
    question: Does a user have a local password login?
  phrasing_ops: 4
  slug: folio-credentials-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The custom API from FOLIO — 3 operation(s) for custom.
  name: FOLIO Custom API
  phrasing_intents:
  - id: createCustomEntityType
    intent: Create a custom entity type
    question: How do I define a new entity type for custom queries?
  - id: getCustomEntityType
    intent: Get a custom entity type
    question: What columns and permissions does a custom entity type have?
  - id: updateCustomEntityType
    intent: Update a custom entity type
    question: How do I change the columns of an existing custom entity type?
  - id: deleteCustomEntityType
    intent: Delete a custom entity type
    question: How do I remove a custom entity type I no longer query?
  - id: getAvailableJoins
    intent: List joins for a custom entity type
    question: Which existing entity types can I join with my custom entity type?
  phrasing_ops: 5
  slug: folio-custom-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Custom Properties API from FOLIO — 3 operation(s) for custom properties.
  name: FOLIO Custom Properties API
  phrasing_intents:
  - id: getCustomPropertyDefinitions
    intent: List license custom property definitions
    question: What custom property definitions are available for licenses?
  - id: postCustomPropertyDefinition
    intent: Create a license custom property definition
    question: How do I add a custom property to licenses?
  - id: getCustomPropertyDefinition
    intent: Get a license custom property definition
    question: What type and category is a given license custom property?
  - id: putCustomPropertyDefinition
    intent: Update a license custom property definition
    question: How do I change the label of an existing license custom property?
  - id: deleteCustomPropertyDefinition
    intent: Delete a license custom property definition
    question: How do I remove a custom property from licenses?
  - id: getCustomPropertyDefinitionContexts
    intent: List contexts used by custom property definitions
    question: Which contexts do custom property definitions use?
  phrasing_ops: 6
  slug: folio-custom-properties-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Custom Property Definitions API from FOLIO — 3 operation(s) for custom property definitions.
  name: FOLIO Custom Property Definitions API
  phrasing_intents:
  - id: getCustomPropertyDefinitions
    intent: List custom property definitions
    question: What custom property definitions are defined in my tenant?
  - id: postCustomPropertyDefinition
    intent: Create a custom property definition
    question: How do I add a custom property to my agreements?
  - id: getCustomPropertyDefinition
    intent: Get a custom property definition
    question: What type and label does a given custom property have?
  - id: putCustomPropertyDefinition
    intent: Update a custom property definition
    question: How do I change the label or type of an existing custom property?
  - id: deleteCustomPropertyDefinition
    intent: Delete a custom property definition
    question: How do I remove a custom property definition?
  - id: getCustomPropertyDefinitionContexts
    intent: List contexts used by custom property definitions
    question: Which contexts are custom property definitions assigned to?
  phrasing_ops: 6
  slug: folio-custom-property-definitions-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Dashboard API from FOLIO — 1 operation(s) for dashboard.
  name: FOLIO Dashboard API
  phrasing_intents:
  - id: getDashboardDefinitions
    intent: List dashboard widget definitions
    question: Which self-service search widgets can I add to my FOLIO dashboard?
  phrasing_ops: 1
  slug: folio-dashboard-api
- description: The declareClaimedReturnedItemAsMissing API from FOLIO — 1 operation(s) for declareclaimedreturneditemasmissing.
  name: FOLIO Declare Claimed Returned Item As Missing API
  phrasing_intents:
  - id: declareClaimedReturnedItemAsMissing
    intent: Declare a claimed returned item as missing
    question: How do I mark a book as missing after the patron claimed it was returned?
  phrasing_ops: 1
  slug: folio-declareclaimedreturneditemasmissing-api
- description: The declareItemLost API from FOLIO — 1 operation(s) for declareitemlost.
  name: FOLIO Declare Item Lost API
  phrasing_intents:
  - id: declareItemLost
    intent: Declare an item lost
    question: How do I mark a loaned item as lost?
  phrasing_ops: 1
  slug: folio-declareitemlost-api
- description: The Default API from FOLIO — 2 operation(s) for default.
  name: FOLIO Default API
  phrasing_intents:
  - id: postTenant
    intent: Start a tenant operation
    question: How do I start a tenant operation through the API?
  - id: getTenantJob
    intent: Get a tenant operation job
    question: Has my tenant operation finished?
  - id: deleteTenantJob
    intent: Delete a tenant operation job
    question: How do I cancel a tenant operation job?
  phrasing_ops: 3
  slug: folio-default-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The deployment API from FOLIO — 2 operation(s) for deployment.
  name: FOLIO Deployment API
  phrasing_intents:
  - id: deployModuleInstance
    intent: Deploy a module instance
    question: How do I launch a new instance of a module on a node?
  - id: getAllDeployedModuleInstances
    intent: List deployed module instances
    question: Which module instances are deployed across my nodes?
  - id: getDeployedModuleInstance
    intent: Get a deployed module instance's descriptor
    question: What deployment descriptor is configured for a deployed module instance?
  - id: deleteDeployedModuleInstance
    intent: Shut down a deployed module instance
    question: How do I shut down a running module instance?
  phrasing_ops: 4
  slug: folio-deployment-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The discovery API from FOLIO — 8 operation(s) for discovery.
  name: FOLIO Discovery API
  phrasing_intents:
  - id: createDiscovery
    intent: Register a new discovery instance
    question: How do I register a new service instance in discovery?
  - id: getAllDiscoveries
    intent: List all service discovery instances
    question: Which services are currently registered in discovery?
  - id: deleteAllDiscoveries
    intent: Remove all discovery instances
    question: Can I clear every registered service instance at once?
  - id: getDiscoveriesByService
    intent: List discovery instances for a service
    question: Which instances of a service are registered in discovery?
  - id: deleteDiscoveriesByService
    intent: Remove all discovery instances of a service
    question: How do I unregister every instance of a service?
  - id: getDiscoveryByInstance
    intent: Get a discovery instance
    question: What registration exists for a specific instance of a service?
  - id: deleteDiscoveryByInstance
    intent: Remove a discovery instance
    question: How do I unregister a single instance of a service?
  - id: getAllDiscoveryHealth
    intent: Get health of all discovery services
    question: Is every discovered service up and responding?
  phrasing_ops: 13
  slug: folio-discovery-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Download Record API from FOLIO — 1 operation(s) for download record.
  name: FOLIO Download Record API
  phrasing_intents:
  - id: downloadRecordById
    intent: Download a single authority or instance record
    question: How do I download one authority or instance record by its id?
  phrasing_ops: 1
  slug: folio-download-record-api
- description: The ecs-request-transactions API from FOLIO — 1 operation(s) for ecs-request-transactions.
  name: FOLIO Ecs Request Transactions API
  phrasing_intents:
  - id: createEcsRequestTransactions
    intent: Create an ECS request transaction
    question: How do I create an ECS request transaction for an existing TLR?
  - id: updateEcsRequestTransaction
    intent: Update an ECS request transaction
    question: Can I change the pickup location on an ECS request transaction?
  phrasing_ops: 2
  slug: folio-ecs-request-transactions-api
- description: The ecsLoans API from FOLIO — 4 operation(s) for ecsloans.
  name: FOLIO Ecs Loans API
  phrasing_intents:
  - id: checkOutByBarcode
    intent: Check out an item to a patron
    question: How do I lend a book to a patron by barcode?
  - id: declareItemLost
    intent: Declare an item lost
    question: How do I mark an item as lost?
  - id: claimItemReturned
    intent: Record an item returned
    question: How do I record that a patron returned an item?
  - id: declareClaimedReturnedItemAsMissing
    intent: Declare a returned item missing
    question: How do I mark an item as missing after it was claimed returned?
  phrasing_ops: 4
  slug: folio-ecsloans-api
- description: The ecsRequestExternal API from FOLIO — 2 operation(s) for ecsrequestexternal.
  name: FOLIO Ecs Request External API
  phrasing_intents:
  - id: postEcsRequestExternal
    intent: Request an item from another library (circulation BFF)
    question: How do I request an item from another library through the circulation BFF?
  - id: postTlrCreateEcsRequestExternal
    intent: Request an item externally via TLR
    question: How do I place an external item request through TLR?
  phrasing_ops: 2
  slug: folio-ecsrequestexternal-api
- description: The ecsTlr API from FOLIO — 2 operation(s) for ecstlr.
  name: FOLIO Ecs Tlr API
  phrasing_intents:
  - id: postEcsTlr
    intent: Place an item request through ECS TLR
    question: How do I place a request for an item through the ECS TLR endpoint?
  - id: getEcsTlrById
    intent: Get an ECS TLR request
    question: How do I look up an ECS TLR request by its ID?
  - id: putEcsTlrById
    intent: Update an ECS TLR request
    question: How do I change the request type on an existing ECS TLR request?
  - id: deleteEcsTlrById
    intent: Delete an ECS TLR request
    question: How do I remove an ECS TLR request?
  phrasing_ops: 4
  slug: folio-ecstlr-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The entitlement API from FOLIO — 2 operation(s) for entitlement.
  name: FOLIO Entitlement API
  phrasing_intents:
  - id: create
    intent: Install or enable applications for a tenant
    question: How do I install an application for a tenant?
  - id: upgrade
    intent: Upgrade applications for a tenant
    question: How do I upgrade an application for a tenant?
  - id: findByQueryOrTenantName
    intent: Find entitlements by query or tenant
    question: Which applications are entitled to a particular tenant?
  - id: delete
    intent: Revoke application installations for a tenant
    question: How do I revoke an application from a tenant?
  - id: applyState
    intent: Set the desired application state for a tenant
    question: How do I make a tenant's entitled applications match a desired list?
  phrasing_ops: 5
  slug: folio-entitlement-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The entitlement-application API from FOLIO — 1 operation(s) for entitlement-application.
  name: FOLIO Entitlement Application API
  phrasing_intents:
  - id: findEntitledApplicationsByTenantName
    intent: List applications entitled to a tenant
    question: Which applications is a given tenant entitled to?
  phrasing_ops: 1
  slug: folio-entitlement-application-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Entitlement Log API from FOLIO — 2 operation(s) for entitlement log.
  name: FOLIO Entitlement Log API
  phrasing_intents:
  - id: getEntitlementlogEntries
    intent: List entitlement log entries
    question: What entitlements have been granted or revoked in my ERM agreements?
  - id: getEntitlementLogEntry
    intent: Get one entitlement log entry
    question: What happened in a specific entitlement log entry?
  phrasing_ops: 2
  slug: folio-entitlement-log-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The entitlement-module API from FOLIO — 1 operation(s) for entitlement-module.
  name: FOLIO Entitlement Module API
  phrasing_intents:
  - id: getModuleEntitlements
    intent: List a module's entitlements
    question: Which entitlements are granted to a module?
  phrasing_ops: 1
  slug: folio-entitlement-module-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The entitlement-validation API from FOLIO — 1 operation(s) for entitlement-validation.
  name: FOLIO Entitlement Validation API
  phrasing_intents:
  - id: validate
    intent: Validate an entitlement request
    question: How do I check whether a tenant is entitled to certain applications?
  phrasing_ops: 1
  slug: folio-entitlement-validation-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Entitlements API from FOLIO — 2 operation(s) for entitlements.
  name: FOLIO Entitlements API
  phrasing_intents:
  - id: getEntitlements
    intent: List entitlements for an agreement
    question: Which journals or packages does an agreement cover?
  - id: postEntitlement
    intent: Create an entitlement for an agreement
    question: How do I add a new entitlement line to an agreement?
  - id: getEntitlement
    intent: Get one entitlement
    question: What coverage and dates does a specific entitlement have?
  - id: putEntitlement
    intent: Update an entitlement
    question: How do I extend the end date of an entitlement?
  - id: deleteEntitlement
    intent: Delete an entitlement
    question: How do I remove an entitlement line from an agreement?
  phrasing_ops: 5
  slug: folio-entitlements-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The entity-types API from FOLIO — 7 operation(s) for entity-types.
  name: FOLIO Entity Types API
  phrasing_intents:
  - id: getEntityType
    intent: Get an entity type definition
    question: What columns and settings does a given entity type have?
  - id: updateEntityTypeUsedBy
    intent: Record which modules use an entity type
    question: How do I note that a module uses a particular entity type?
  - id: getColumnValues
    intent: Get the values of an entity type column
    question: What values exist in a column of an entity type?
  - id: getFieldValues
    intent: List the distinct values of an entity type field
    question: How do I see every value stored in a field of an entity type, including nested fields?
  - id: createCustomEntityType
    intent: Create a custom entity type
    question: How do I define a new entity type for my tenant?
  - id: getCustomEntityType
    intent: Get a custom entity type
    question: What columns and settings does a custom entity type have?
  - id: updateCustomEntityType
    intent: Update a custom entity type
    question: How do I change the columns or permissions of a custom entity type?
  - id: deleteCustomEntityType
    intent: Delete a custom entity type
    question: How do I remove a custom entity type I no longer need?
  phrasing_ops: 11
  slug: folio-entity-types-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The environment API from FOLIO — 2 operation(s) for environment.
  name: FOLIO Environment API
  phrasing_intents:
  - id: createEnvironmentEntry
    intent: Add an environment variable
    question: How do I add a new environment variable?
  - id: getAllEnvironmentEntries
    intent: List all environment variables
    question: Which environment variables are set in my environment?
  - id: getEnvironmentEntry
    intent: Get one environment variable
    question: What value is set for a specific environment variable?
  - id: deleteEnvironmentEntry
    intent: Remove an environment variable
    question: How do I remove an environment variable?
  phrasing_ops: 4
  slug: folio-environment-api
- description: The Eusage Reports API from FOLIO — 11 operation(s) for eusage reports.
  name: FOLIO Eusage Reports API
  phrasing_intents:
  - id: getReportTitles
    intent: List titles for an eUsage report
    question: Which titles are matched, ignored or unmatched in an eUsage report?
  - id: postReportTitles
    intent: Submit titles to an eUsage report
    question: How do I post titles with links to the knowledge base?
  - id: getReportPackages
    intent: List KB title to package relationships
    question: Which packages contain a given title in an eUsage report?
  - id: postFromCounter
    intent: Parse a counter report into an eUsage report
    question: How do I import a counter report into an eUsage report?
  - id: getTitleData
    intent: Get title-level usage data
    question: What usage data is available per title in an eUsage report?
  - id: getReportData
    intent: Get parsed agreement usage data
    question: What usage data has been parsed from agreements?
  - id: postFromAgreement
    intent: Parse an agreement into report data
    question: How do I parse an agreement into an eUsage report?
  - id: getUseOverTime
    intent: Show usage over time for an agreement
    question: How has usage of an agreement changed over time?
  phrasing_ops: 12
  slug: folio-eusage-reports-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The event-controller API from FOLIO — 1 operation(s) for event-controller.
  name: FOLIO Event Controller API
  phrasing_intents:
  - id: postHandleEventsWithFile
    intent: Send a file to the event handler
    question: How do I post a file to the event handler?
  phrasing_ops: 1
  slug: folio-event-controller-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Expire Jobs API from FOLIO — 1 operation(s) for expire jobs.
  name: FOLIO Expire Jobs API
  phrasing_intents:
  - id: postExpireJobExecution
    intent: Expire long-running jobs
    question: How do I expire a long-running job that is stuck?
  phrasing_ops: 1
  slug: folio-expire-jobs-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Export All API from FOLIO — 1 operation(s) for export all.
  name: FOLIO Export All API
  phrasing_intents:
  - id: postExportAll
    intent: Export all records of a type
    question: How do I export every record of a given type?
  phrasing_ops: 1
  slug: folio-export-all-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Export API from FOLIO — 4 operation(s) for export.
  name: FOLIO Export API
  phrasing_intents:
  - id: exportAll
    intent: Export all entitled resources as JSON
    question: How do I export every entitled resource in my tenant as JSON?
  - id: postDataExport
    intent: Start a data export job
    question: How do I kick off a data export for a file definition and job profile?
  - id: exportAllFormat
    intent: Export all entitled resources in a format
    question: Can I export all entitled resources as a KBART file?
  - id: exportCurrent
    intent: Export currently entitled resources as JSON
    question: How do I export only the resources my tenant currently holds?
  - id: exportCurrentFormat
    intent: Export currently entitled resources in a format
    question: Can I get the current entitlements as a KBART file?
  phrasing_ops: 5
  slug: folio-export-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Export Authority Deleted API from FOLIO — 1 operation(s) for export authority deleted.
  name: FOLIO Export Authority Deleted API
  phrasing_intents:
  - id: postExportDeletedAuthority
    intent: Export records deleted from the authority
    question: Can I export the authority records that were deleted?
  phrasing_ops: 1
  slug: folio-export-authority-deleted-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Export Deleted API from FOLIO — 1 operation(s) for export deleted.
  name: FOLIO Export Deleted API
  phrasing_intents:
  - id: postExportDeletedMarcIds
    intent: Export deleted MARC record IDs
    question: How do I get the IDs of MARC records deleted in a date range?
  phrasing_ops: 1
  slug: folio-export-deleted-api
- baseURL: /remote-storage/
  baseurl_source: spec
  description: The Extended Mappings API from FOLIO — 4 operation(s) for extended mappings.
  name: FOLIO Extended Mappings API
  phrasing_intents:
  - id: postExtendedRemoteLocationConfigurationMapping
    intent: Map a remote storage to a final location
    question: How do I map a remote storage configuration to a final location?
  - id: getExtendedRemoteLocationConfigurationMappings
    intent: List remote location mappings
    question: Which remote storage configurations have mappings to final locations?
  - id: getExtendedRemoteLocationConfigurationMappingsById
    intent: Get a remote location mapping
    question: What remote mapping exists for a given final location?
  - id: deleteOriginalLocationByRemoteStorageConfigurationIdAndOriginalLocationId
    intent: Remove a remote location mapping
    question: How do I unmap an original location from a remote storage?
  - id: getExtendedRemoteLocationConfigurationMappingsLocations
    intent: List original locations mapped to a remote storage
    question: Which original locations are mapped to a particular remote storage?
  phrasing_ops: 5
  slug: folio-extended-mappings-api
- baseURL: /
  baseurl_source: spec
  description: The External API from FOLIO — 4 operation(s) for external.
  name: FOLIO External API
  phrasing_intents:
  - id: directoryEntry
    intent: Look up an external directory entry
    question: How do I look up an external directory entry by slug?
  - id: iso18626
    intent: Receive an ISO 18626 XML message
    question: How do I send an ISO 18626 XML message to the ILL service?
  - id: statistics
    intent: Get ILL service statistics
    question: What are the ILL service statistics for a symbol?
  - id: statusReport
    intent: Get a brief ILL status report
    question: Is the ILL service up and running right now?
  phrasing_ops: 4
  slug: folio-external-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides endpoints to retrieve aggregated information (facets) about records, such as counts of records by specific fields or ranges of values. This can be used for faceted search or browsing.
  name: FOLIO Facets API
  phrasing_intents:
  - id: getFacets
    intent: Get facets for a record type
    question: Which facets can I use to filter a record type's search results?
  phrasing_ops: 1
  slug: folio-facets-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The File Definitions API from FOLIO — 3 operation(s) for file definitions.
  name: FOLIO File Definitions API
  phrasing_intents:
  - id: postFileDefinition
    intent: Upload a file definition
    question: How do I upload a file definition for a data export?
  - id: getFileDefinitionById
    intent: Get a file definition
    question: What status and size does a file definition have?
  - id: uploadFile
    intent: Upload a file to a definition
    question: How do I upload the actual file to a file definition?
  phrasing_ops: 3
  slug: folio-file-definitions-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Files API from FOLIO — 6 operation(s) for files.
  name: FOLIO Files API
  phrasing_intents:
  - id: getFiles
    intent: List electronic resource files
    question: Which electronic resource files are stored in my tenant?
  - id: postFiles
    intent: Upload an electronic resource file
    question: How do I upload a license or agreement file to ERM?
  - id: getFile
    intent: Get an electronic resource file
    question: What are the details of one ERM file?
  - id: deleteFile
    intent: Delete an electronic resource file
    question: How do I delete an electronic resource file?
  - id: getFileRaw
    intent: Download an electronic resource file's raw content
    question: How do I download the actual bytes of an ERM file?
  - id: getLicensesFiles
    intent: List license files
    question: Which license files are stored in my tenant?
  - id: postFile
    intent: Upload a license file
    question: How do I upload a license file?
  - id: getLicensesFilesByFileId
    intent: Get a license file
    question: What are the details of one license file?
  phrasing_ops: 10
  slug: folio-files-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The flow API from FOLIO — 6 operation(s) for flow.
  name: FOLIO Flow API
  phrasing_intents:
  - id: findFlows
    intent: Find entitlement flows
    question: Which entitlement flows match a CQL query?
  - id: getFlowById
    intent: Get an entitlement flow
    question: What are the details of one entitlement flow?
  - id: findApplicationFlows
    intent: Find application entitlement flows
    question: Which application entitlement flows match a CQL query?
  - id: getApplicationFlowById
    intent: Get an application entitlement flow
    question: What are the details of one application entitlement flow?
  - id: getApplicationFlowStages
    intent: List stages of an application flow
    question: What stages make up an application entitlement flow?
  - id: getApplicationFlowStageByName
    intent: Get one stage of an application flow
    question: What does a specific stage of an application flow contain?
  phrasing_ops: 6
  slug: folio-flow-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The forgotten-username-password API from FOLIO — 2 operation(s) for forgotten-username-password.
  name: FOLIO Forgotten Username Password API
  phrasing_intents:
  - id: resetForgottenPassword
    intent: Send a password reset link
    question: How do I send a password reset link to a user who forgot their password?
  - id: recoverForgottenUsername
    intent: Send a username reminder
    question: How do I help a user recover their username?
  phrasing_ops: 2
  slug: folio-forgotten-username-password-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The fqlQuery API from FOLIO — 6 operation(s) for fqlquery.
  name: FOLIO Fql Query API
  phrasing_intents:
  - id: runFqlQuery
    intent: Run an FQL query synchronously
    question: How do I run a query on a Folio entity type and get results back right away?
  - id: runFqlQueryAsync
    intent: Run an FQL query asynchronously
    question: Can I submit a long-running FQL query and check on it later?
  - id: getQuery
    intent: Get an async query's status and results
    question: Has my submitted async query finished, and what did it return?
  - id: deleteQuery
    intent: Delete an async query and its results
    question: Can I delete a query I submitted so its results are gone?
  - id: getSortedIds
    intent: Get query results in sorted order
    question: How do I get the ids of a query's results sorted by the entity type's sort order?
  - id: getContents
    intent: Fetch content for a list of ids
    question: How do I fetch the actual content for a batch of ids?
  - id: getContentsPrivileged
    intent: Fetch content as a specified user
    question: Can I fetch content as a different user, like a proxy?
  - id: getQueryStatusSummaries
    intent: List running query statuses
    question: Which queries are currently running and how many results have they returned?
  phrasing_ops: 8
  slug: folio-fqlquery-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The fqmVersion API from FOLIO — 2 operation(s) for fqmversion.
  name: FOLIO Fqm Version API
  phrasing_intents:
  - id: getFqmVersion
    intent: Get the fqm version
    question: Which version of fqm is my instance running?
  - id: fqmMigrate
    intent: Migrate fqm
    question: How do I start an fqm migration?
  phrasing_ops: 2
  slug: folio-fqmversion-api
- description: The getAllowedServicePoints API from FOLIO — 1 operation(s) for getallowedservicepoints.
  name: FOLIO Get Allowed Service Points API
  phrasing_intents:
  - id: getCirculationBffRequestsAllowedServicePoints
    intent: List service points a request can circulate to
    question: Which service points can a hold or recall be filled at for a patron?
  phrasing_ops: 1
  slug: folio-getallowedservicepoints-api
- description: The getCirculationLoanById API from FOLIO — 1 operation(s) for getcirculationloanbyid.
  name: FOLIO Get Circulation Loan By ID API
  phrasing_intents:
  - id: getCirculationLoanById
    intent: Get a circulation loan
    question: How do I look up a loan in the circulation system by its ID?
  phrasing_ops: 1
  slug: folio-getcirculationloanbyid-api
- description: The getCirculationLoans API from FOLIO — 1 operation(s) for getcirculationloans.
  name: FOLIO Get Circulation Loans API
  phrasing_intents:
  - id: findCirculationLoansByQuery
    intent: Find circulation loans
    question: How do I find circulation loans matching a query?
  phrasing_ops: 1
  slug: folio-getcirculationloans-api
- description: The getCirculationRequests API from FOLIO — 1 operation(s) for getcirculationrequests.
  name: FOLIO Get Circulation Requests API
  phrasing_intents:
  - id: getRequests
    intent: Search ECS and Circulation requests
    question: How do I find all the requests in the circulation system?
  phrasing_ops: 1
  slug: folio-getcirculationrequests-api
- description: The getExternalUsers API from FOLIO — 1 operation(s) for getexternalusers.
  name: FOLIO Get External Users API
  phrasing_intents:
  - id: getExternalUsers
    intent: Look up a user by external ID
    question: How do I find a user in a tenant by their external system ID?
  phrasing_ops: 1
  slug: folio-getexternalusers-api
- description: The getInstancesByQuery API from FOLIO — 1 operation(s) for getinstancesbyquery.
  name: FOLIO Get Instances By Query API
  phrasing_intents:
  - id: getCirculationBffRequestsSearchInstances
    intent: Find items by query
    question: How do I find items matching a query?
  phrasing_ops: 1
  slug: folio-getinstancesbyquery-api
- description: The getInventoryItemsByQuery API from FOLIO — 1 operation(s) for getinventoryitemsbyquery.
  name: FOLIO Get Inventory Items By Query API
  phrasing_intents:
  - id: getCirculationBffInventoryItems
    intent: Find items in the circulation BFF inventory
    question: How do I find items in the circulation BFF inventory by query?
  phrasing_ops: 1
  slug: folio-getinventoryitemsbyquery-api
- description: The getPickSlips API from FOLIO — 1 operation(s) for getpickslips.
  name: FOLIO Get Pick Slips API
  phrasing_intents:
  - id: getPickSlips
    intent: Get hold slips for a service point
    question: What items are waiting for pickup at a service point?
  phrasing_ops: 1
  slug: folio-getpickslips-api
- description: The getSearchSlips API from FOLIO — 1 operation(s) for getsearchslips.
  name: FOLIO Get Search Slips API
  phrasing_intents:
  - id: getSearchSlips
    intent: Get search slips for a service point
    question: What search slips are waiting at a service point?
  phrasing_ops: 1
  slug: folio-getsearchslips-api
- description: The graph API from FOLIO — 1 operation(s) for graph.
  name: FOLIO Graph API
  phrasing_intents:
  - id: getResourceGraphById
    intent: Get a resource graph
    question: How do I get the graph of a linked data resource?
  phrasing_ops: 1
  slug: folio-graph-api
- baseURL: /inventory
  baseurl_source: spec
  description: The holdings API from FOLIO — 1 operation(s) for holdings.
  name: FOLIO Holdings API
  phrasing_intents:
  - id: getHoldings
    intent: Search holdings by keyword
    question: How do I find holdings matching a keyword?
  phrasing_ops: 1
  slug: folio-holdings-api
- baseURL: /inventory
  baseurl_source: spec
  description: The holdingsNoteTypes API from FOLIO — 1 operation(s) for holdingsnotetypes.
  name: FOLIO Holdings Note Types API
  phrasing_intents:
  - id: getHoldingsNoteTypes
    intent: List holdings note types
    question: What kinds of note types can be attached to holdings?
  phrasing_ops: 1
  slug: folio-holdingsnotetypes-api
- description: The hub API from FOLIO — 1 operation(s) for hub.
  name: FOLIO Hub API
  phrasing_intents:
  - id: getHubPreviewByUri
    intent: Preview a remote Hub resource
    question: Can I see a preview of a remote Hub resource before saving it?
  - id: saveHubByUri
    intent: Save a remote Hub resource
    question: How do I save a remote Hub resource?
  phrasing_ops: 2
  slug: folio-hub-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Identifiers API from FOLIO — 3 operation(s) for identifiers.
  name: FOLIO Identifiers API
  phrasing_intents:
  - id: getIdentifiers
    intent: List identifier records
    question: Which identifiers are used across my electronic resource packages?
  - id: getIdentifier
    intent: Get an identifier record
    question: What does a single identifier record contain?
  - id: getIdentifierNamespaces
    intent: List identifier namespaces
    question: Which identifier namespaces are available for my agreements?
  phrasing_ops: 3
  slug: folio-identifiers-api
- baseURL: /inventory
  baseurl_source: spec
  description: The identifierTypes API from FOLIO — 1 operation(s) for identifiertypes.
  name: FOLIO Identifier Types API
  phrasing_intents:
  - id: getIdentifierTypes
    intent: List inventory identifier types
    question: What kinds of identifiers can I use for inventory items?
  phrasing_ops: 1
  slug: folio-identifiertypes-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The idp-migration API from FOLIO — 1 operation(s) for idp-migration.
  name: FOLIO Idp Migration API
  phrasing_intents:
  - id: linkUserIdpMigration
    intent: Link users to a central tenant IDP migration
    question: How do I link users to a central tenant for identity provider migration?
  - id: unlinkUserIdpMigration
    intent: Unlink users from a central tenant IDP migration
    question: How do I unlink users from a central tenant IDP migration?
  phrasing_ops: 2
  slug: folio-idp-migration-api
- description: The import API from FOLIO — 2 operation(s) for import.
  name: FOLIO Import API
  phrasing_intents:
  - id: import-file
    intent: Import a JSON file of linked data
    question: How do I load a JSON file of linked data into Folio?
  - id: import-url
    intent: Import linked data from a URL
    question: How do I pull linked data from a remote URL?
  phrasing_ops: 2
  slug: folio-import-api
- description: The import, job API from FOLIO — 3 operation(s) for import, job.
  name: FOLIO import, job API
  phrasing_intents:
  - id: getJobInfo
    intent: Get an RDF import job's status
    question: Has my RDF import job finished?
  - id: getFailedLines
    intent: Download failed RDF lines from an import
    question: Which RDF lines failed to import in a job?
  - id: stopJob
    intent: Stop a running RDF import job
    question: Can I cancel an RDF import job that is still running?
  phrasing_ops: 3
  slug: folio-import-job-api
- description: The import, start API from FOLIO — 1 operation(s) for import, start.
  name: FOLIO import, start API
  phrasing_intents:
  - id: startImport
    intent: Start a linked data import
    question: How do I kick off a linked data import from an S3 file?
  phrasing_ops: 1
  slug: folio-import-start-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides endpoints to manage the search index, including creating or updating mappings, settings, and manually populating the index with records from external sources (e.g., inventory).
  name: FOLIO Index Management API
  phrasing_intents:
  - id: createIndices
    intent: Create an index for a resource
    question: How do I create an index for a resource in a tenant?
  - id: updateMappings
    intent: Create index mappings for a resource
    question: How do I create mappings for a resource's index?
  - id: indexRecords
    intent: Index records into Elasticsearch
    question: How do I push existing records into the search index?
  - id: updateIndexDynamicSettings
    intent: Update index dynamic settings
    question: How do I change dynamic index settings like refresh intervals?
  - id: reindexInventoryRecords
    intent: Reindex inventory records
    question: How do I reindex inventory records for a resource?
  - id: getReindexStatus
    intent: Check reindex status for instance records
    question: Which instance record reindex jobs are still running?
  - id: reindexInstanceRecords
    intent: Reindex all instance records
    question: How do I reindex every instance record in a tenant?
  - id: reindexUploadInstanceRecords
    intent: Reindex instance records from a file upload
    question: How do I reindex instance records from an uploaded file?
  phrasing_ops: 9
  slug: folio-index-management-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The inn-reach-circulation API from FOLIO — 16 operation(s) for inn-reach-circulation.
  name: FOLIO Inn Reach Circulation API
  slug: folio-inn-reach-circulation-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The inn-reach-recall-user API from FOLIO — 1 operation(s) for inn-reach-recall-user.
  name: FOLIO Inn Reach Recall User API
  phrasing_intents:
  - id: saveInnReachRecallUser
    intent: Add a recall user to a central server
    question: How do I add a new user to Inn-Reach recall?
  - id: getCentralServerRecallUser
    intent: Get a central server's recall user
    question: Which user is set up for recall on an Inn-Reach central server?
  - id: updateCentralServerRecallUser
    intent: Set a central server's recall user
    question: How do I change the recall user on a central server?
  phrasing_ops: 3
  slug: folio-inn-reach-recall-user-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The inn-reach-transaction API from FOLIO — 16 operation(s) for inn-reach-transaction.
  name: FOLIO Inn Reach Transaction API
  phrasing_intents:
  - id: getAllTransactions
    intent: List INN-Reach transactions
    question: What transactions have been processed through INN-Reach?
  - id: getInnReachTransaction
    intent: Get one INN-Reach transaction
    question: What state is a particular INN-Reach transaction in?
  - id: updateInnReachTransaction
    intent: Update an INN-Reach transaction
    question: Can I change the state of an existing INN-Reach transaction?
  - id: checkInPatronHoldItem
    intent: Check in a patron's hold item
    question: How do I record that a patron's hold item has been received?
  - id: checkInPatronHoldUnshippedItem
    intent: Check in an unshipped patron hold item
    question: How do I check in an item that arrived without being announced as shipped?
  - id: finalCheckInItemHold
    intent: Final check-in of an item loan
    question: How do I record the final return of an item borrowed through INN-Reach?
  - id: transferItemHold
    intent: Transfer a patron's item hold to another item
    question: Can I move a patron's hold on one item to a different item?
  - id: checkOutPatronHoldItem
    intent: Check out a patron's hold item
    question: How do I check a patron's hold item out to them?
  phrasing_ops: 17
  slug: folio-inn-reach-transaction-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The instance-authority-links-statistics API from FOLIO — 2 operation(s) for instance-authority-links-statistics.
  name: FOLIO Instance Authority Links Statistics API
  phrasing_intents:
  - id: getAuthorityLinksStats
    intent: Get authority link update statistics
    question: How many authority links were updated in a date range?
  - id: getLinkedBibUpdateStats
    intent: Get linked bib update statistics
    question: How many linked bibliographic records were updated?
  phrasing_ops: 2
  slug: folio-instance-authority-links-statistics-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The instance-links API from FOLIO — 1 operation(s) for instance-links.
  name: FOLIO Instance Links API
  phrasing_intents:
  - id: getInstanceLinks
    intent: Get links for an instance
    question: What links are attached to a given instance?
  - id: updateInstanceLinks
    intent: Update links for an instance
    question: How do I replace the links on an instance?
  phrasing_ops: 2
  slug: folio-instance-links-api
- baseURL: /inventory
  baseurl_source: spec
  description: The instanceFormats API from FOLIO — 1 operation(s) for instanceformats.
  name: FOLIO Instance Formats API
  phrasing_intents:
  - id: getInstanceFormats
    intent: List instance formats
    question: What instance formats are available for inventory records?
  phrasing_ops: 1
  slug: folio-instanceformats-api
- baseURL: /inventory
  baseurl_source: spec
  description: The instanceNoteTypes API from FOLIO — 1 operation(s) for instancenotetypes.
  name: FOLIO Instance Note Types API
  phrasing_intents:
  - id: getInstanceNoteTypes
    intent: List instance note types
    question: What kinds of notes can be attached to inventory instances?
  phrasing_ops: 1
  slug: folio-instancenotetypes-api
- baseURL: /inventory
  baseurl_source: spec
  description: The instances API from FOLIO — 4 operation(s) for instances.
  name: FOLIO Instances API
  phrasing_intents:
  - id: getInstance
    intent: Get an inventory instance
    question: How do I look up a book instance by its ID in FOLIO inventory?
  - id: getInstanceSummary
    intent: Get an inventory instance's summary
    question: Can I get a quick summary of an inventory instance?
  - id: getSharingInstances
    intent: List sharing instances
    question: Which instances are currently shared between consortia members?
  - id: startSharingInstance
    intent: Share an instance with a tenant
    question: How do I share an instance with another tenant in a consortium?
  - id: getSharingInstanceById
    intent: Get a sharing instance
    question: How do I check the status of a sharing request?
  phrasing_ops: 5
  slug: folio-instances-api
- baseURL: /inventory
  baseurl_source: spec
  description: The instanceTypes API from FOLIO — 1 operation(s) for instancetypes.
  name: FOLIO Instance Types API
  phrasing_intents:
  - id: getInstanceTypes
    intent: List inventory instance types
    question: What instance types are available for inventory?
  phrasing_ops: 1
  slug: folio-instancetypes-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Internal Contacts API from FOLIO — 2 operation(s) for internal contacts.
  name: FOLIO Internal Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List internal contacts
    question: Who are the internal contacts on my agreements?
  - id: getContact
    intent: Get an internal contact
    question: How do I look up one internal contact by ID?
  phrasing_ops: 2
  slug: folio-internal-contacts-api
- baseURL: /inventory
  baseurl_source: spec
  description: The Inventory API from FOLIO — 4 operation(s) for inventory.
  name: FOLIO Inventory API
  phrasing_intents:
  - id: getInstancesByQuery
    intent: Search inventory instances by keyword
    question: How do I search FOLIO inventory instances by keyword?
  - id: getAuthoritiesByQuery
    intent: Search authority records
    question: How do I look up authority records by keyword?
  - id: downloadAuthorityById
    intent: Download an authority record
    question: How do I download a single authority record by its ID?
  - id: downloadInstanceById
    intent: Download an inventory instance
    question: How do I download a single inventory instance record?
  phrasing_ops: 4
  slug: folio-inventory-api
- description: The Inventory Batch Upsert Hrid API from FOLIO — 1 operation(s) for inventory batch upsert hrid.
  name: FOLIO Inventory Batch Upsert Hrid API
  phrasing_intents:
  - id: batchUpsertByHrid
    intent: Upsert inventory records by HRID
    question: How do I create or update inventory records using their HRID?
  phrasing_ops: 1
  slug: folio-inventory-batch-upsert-hrid-api
- description: The Inventory Import API from FOLIO — 26 operation(s) for inventory import.
  name: FOLIO Inventory Import API
  phrasing_intents:
  - id: getChannels
    intent: List inventory import channels
    question: Which import channels are configured for inventory data?
  - id: postChannel
    intent: Create an inventory import channel
    question: How do I create a new channel to import inventory data from XML files?
  - id: getChannel
    intent: Get an inventory import channel
    question: What transformation and harvest URL does a specific import channel use?
  - id: putChannel
    intent: Update an inventory import channel
    question: Can I change the harvest URL on an existing import channel?
  - id: deleteChannel
    intent: Delete an inventory import channel
    question: How do I remove an import channel I no longer use?
  - id: uploadXmlRecords
    intent: Load an XML file into an import channel
    question: How do I load an XML file directly into an import channel?
  - id: harvestXmlRecords
    intent: Harvest XML files from a URL into a channel
    question: Can an import channel pull XML inventory data from a configured URL?
  - id: echoTransformation
    intent: Preview XML transformation
    question: Can I transform a sample XML record without importing it?
  phrasing_ops: 44
  slug: folio-inventory-import-api
- description: The Inventory Upsert Hrid API from FOLIO — 2 operation(s) for inventory upsert hrid.
  name: FOLIO Inventory Upsert Hrid API
  phrasing_intents:
  - id: singleRecordUpsertByHrid
    intent: Create or update an instance with holdings and items
    question: How do I create or update an instance by its HRID with holdings and items?
  - id: deleteInstanceByHrid
    intent: Delete an instance and its holdings and items
    question: How do I delete an instance and its holdings and items by HRID?
  - id: getInventoryRecordSet
    intent: Get an instance with its holdings and items
    question: How do I fetch an instance along with its holdings and items by HRID?
  phrasing_ops: 3
  slug: folio-inventory-upsert-hrid-api
- baseURL: /inventory
  baseurl_source: spec
  description: The inventoryViewInstances API from FOLIO — 1 operation(s) for inventoryviewinstances.
  name: FOLIO Inventory View Instances API
  phrasing_intents:
  - id: getInventoryViewInstances
    intent: List inventory views
    question: What inventory views are available in my tenant?
  phrasing_ops: 1
  slug: folio-inventoryviewinstances-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The invoke-service API from FOLIO — 1 operation(s) for invoke-service.
  name: FOLIO Invoke Service API
  phrasing_intents:
  - id: invoke
    intent: Invoke any service
    question: Can I call any service through the invoke endpoint?
  phrasing_ops: 1
  slug: folio-invoke-service-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The item-contribution-options-configuration API from FOLIO — 1 operation(s) for item-contribution-options-configuration.
  name: FOLIO Item Contribution Options Configuration API
  phrasing_intents:
  - id: getItemContributionOptionsConfigurationById
    intent: Get a central server's item contribution options
    question: Which item statuses are treated as not available for INN-Reach on a central server?
  - id: updateItemContributionOptionsConfiguration
    intent: Update a central server's item contribution options
    question: How do I change which item statuses are not available on a central server?
  - id: createItemContributionOptionsConfiguration
    intent: Create item contribution options for a central server
    question: How do I set up item contribution options for a new central server?
  phrasing_ops: 3
  slug: folio-item-contribution-options-configuration-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The item-type-mappings API from FOLIO — 1 operation(s) for item-type-mappings.
  name: FOLIO Item Type Mappings API
  phrasing_intents:
  - id: getItemTypeMappingsByServerId
    intent: List a central server's item type mappings
    question: Which item type mappings are configured for a central server?
  - id: updateItemTypeMappings
    intent: Update item type mappings for a server
    question: How do I change the item type mappings on a central server?
  phrasing_ops: 2
  slug: folio-item-type-mappings-api
- baseURL: /caiasoftService/
  baseurl_source: spec
  description: The ItemBarcodes API from FOLIO — 1 operation(s) for itembarcodes.
  name: FOLIO Item Barcodes API
  phrasing_intents:
  - id: getAccessionItem
    intent: Get the item a barcode was accessioned to
    question: Which item was a given barcode accessioned to?
  phrasing_ops: 1
  slug: folio-itembarcodes-api
- baseURL: /inventory
  baseurl_source: spec
  description: The items API from FOLIO — 2 operation(s) for items.
  name: FOLIO Items API
  phrasing_intents:
  - id: getItems
    intent: List inventory items
    question: What items are in our library inventory?
  - id: markItemAsMissingByBarcode
    intent: Mark an item as missing by barcode
    question: How do I record that a book is missing?
  phrasing_ops: 2
  slug: folio-items-api
- baseURL: /data-export-spring/
  baseurl_source: spec
  description: The Job Deletion Intervals API from FOLIO — 2 operation(s) for job deletion intervals.
  name: FOLIO Job Deletion Intervals API
  phrasing_intents:
  - id: getAllJobDeletionIntervals
    intent: List job retention intervals
    question: Which export types have a job deletion interval set?
  - id: createJobDeletionInterval
    intent: Set a job retention interval
    question: How do I keep export jobs of a given type for a set number of days?
  - id: getJobDeletionIntervalByExportType
    intent: Get how long export jobs are kept
    question: How many days does a given export type keep its job data?
  - id: updateJobDeletionInterval
    intent: Change a job retention interval
    question: Can I change how long a given export type's jobs are kept?
  - id: deleteJobDeletionInterval
    intent: Remove a job retention interval
    question: How do I stop keeping jobs of a given export type?
  phrasing_ops: 5
  slug: folio-job-deletion-intervals-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Job Executions API from FOLIO — 3 operation(s) for job executions.
  name: FOLIO Job Executions API
  phrasing_intents:
  - id: getJobExecutionsByQuery
    intent: List data export job executions
    question: Which data export jobs have run recently?
  - id: deleteJobExecutionById
    intent: Delete a data export job execution
    question: How do I remove a failed data export job?
  - id: getLinkToDownloadFiles
    intent: Get a download link for export files
    question: Where do I download the files from a completed export?
  phrasing_ops: 3
  slug: folio-job-executions-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Job Profiles API from FOLIO — 2 operation(s) for job profiles.
  name: FOLIO Job Profiles API
  phrasing_intents:
  - id: getJobProfiles
    intent: List data export job profiles
    question: Which data export job profiles are set up for my data exports?
  - id: postJobProfile
    intent: Create a data export job profile
    question: How do I upload a new job profile for my data exports?
  - id: getJobProfileById
    intent: Get a data export job profile
    question: What destination and protocol does a specific job profile use?
  - id: putJobProfile
    intent: Update a data export job profile
    question: How do I change the destination of an existing job profile?
  - id: deleteJobProfileById
    intent: Delete a data export job profile
    question: How do I remove a job profile I no longer use?
  phrasing_ops: 5
  slug: folio-job-profiles-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Jobs API from FOLIO — 21 operation(s) for jobs.
  name: FOLIO Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List persistent export job records
    question: Which long-running export jobs have run on my tenant?
  - id: getJob
    intent: Get an ERM job
    question: What is the status of a specific ERM job?
  - id: deleteJob
    intent: Delete an ERM job
    question: Can I delete an ERM job record?
  - id: getJobsByType
    intent: List ERM jobs of a type
    question: What ERM jobs of a given type exist in my tenant?
  - id: postComparisonJob
    intent: Queue a comparison job
    question: How do I queue a comparison job to compare two packages?
  - id: postCoverageRegenerationJob
    intent: Queue a coverage regeneration job
    question: How do I regenerate coverage for a package?
  - id: postPackageImportJob
    intent: Queue a package import job
    question: How do I import a package of journals into ERM?
  - id: postKbartImportJob
    intent: Queue a KBART package import job
    question: How do I import a package from a KBART file?
  phrasing_ops: 23
  slug: folio-jobs-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The json-schemas-controller API from FOLIO — 1 operation(s) for json-schemas-controller.
  name: FOLIO JSON Schemas Controller API
  phrasing_intents:
  - id: getSchemas
    intent: Get JSON schemas for the tenant
    question: Where can I fetch the JSON schemas used by my tenant?
  phrasing_ops: 1
  slug: folio-json-schemas-controller-api
- baseURL: https://order-stub.com/
  baseurl_source: spec
  description: The Kafka Stub Endpoint API from FOLIO — 1 operation(s) for kafka stub endpoint.
  name: FOLIO Kafka Stub Endpoint API
  phrasing_intents:
  - id: getKafkaStubEndpoint
    intent: Get the Kafka stub endpoint
    question: Where is the Kafka stub endpoint for testing?
  phrasing_ops: 1
  slug: folio-kafka-stub-endpoint-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The library-mappings API from FOLIO — 1 operation(s) for library-mappings.
  name: FOLIO Library Mappings API
  phrasing_intents:
  - id: getLibraryMappingsByServerId
    intent: List library to Inn-Reach location mappings
    question: Which library mappings are set up for a central server?
  - id: putLibraryMappings
    intent: Replace all library mappings for a server
    question: How do I replace every library mapping on a central server?
  phrasing_ops: 2
  slug: folio-library-mappings-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Licenses API from FOLIO — 5 operation(s) for licenses.
  name: FOLIO Licenses API
  phrasing_intents:
  - id: getLicenses
    intent: List license records
    question: Which licenses are recorded in Folio?
  - id: postLicense
    intent: Create a license record
    question: How do I record a new license?
  - id: getLicense
    intent: Get a license record
    question: What are the details of one license?
  - id: putLicense
    intent: Update a license record
    question: How do I change a license's end date?
  - id: deleteLicense
    intent: Delete a license record
    question: How do I delete a license?
  - id: getLicenseLinkedAgreements
    intent: List agreements linked to a license
    question: Which subscription agreements are linked to a license?
  - id: postLicenseClone
    intent: Clone a license record
    question: How do I copy a license with its terms?
  - id: postLicensesCompareTerms
    intent: Compare license terms side by side
    question: How do I compare a set of licenses side by side?
  phrasing_ops: 8
  slug: folio-licenses-api
- baseURL: /erm/
  baseurl_source: spec
  description: The licenseTerms API from FOLIO — 1 operation(s) for licenseterms.
  name: FOLIO License Terms API
  phrasing_intents:
  - id: getLicenseTerms
    intent: Get license terms for a package
    question: What license terms apply to a particular e-resource package?
  phrasing_ops: 1
  slug: folio-licenseterms-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The linking-rules API from FOLIO — 2 operation(s) for linking-rules.
  name: FOLIO Linking Rules API
  phrasing_intents:
  - id: getInstanceAuthorityLinkingRules
    intent: Get instance-authority linking rules
    question: What instance-authority linking rules are configured?
  - id: getInstanceAuthorityLinkingRuleById
    intent: Get one instance-authority linking rule
    question: Can I fetch a single instance-authority linking rule by ID?
  - id: patchInstanceAuthorityLinkingRuleById
    intent: Update an instance-authority linking rule
    question: Can I turn auto-linking on or off for an instance-authority rule?
  phrasing_ops: 3
  slug: folio-linking-rules-api
- baseURL: https://localhost:8081
  baseurl_source: spec
  description: The links-suggestions API from FOLIO — 1 operation(s) for links-suggestions.
  name: FOLIO Links Suggestions API
  phrasing_intents:
  - id: suggestLinksForMarcRecord
    intent: Suggest links for MARC records
    question: How do I get suggested links for a batch of MARC records?
  phrasing_ops: 1
  slug: folio-links-suggestions-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The list API from FOLIO — 6 operation(s) for list.
  name: FOLIO List API
  phrasing_intents:
  - id: getAllLists
    intent: List saved lists
    question: Which saved lists do I have in Folio?
  - id: createList
    intent: Create a saved list
    question: How do I save a frequently used query as a list?
  - id: deleteList
    intent: Delete a saved list
    question: How do I permanently delete a saved list?
  - id: getListById
    intent: Get a saved list
    question: What are the details of one saved list?
  - id: updateList
    intent: Update a saved list
    question: How do I change the query behind an existing list?
  - id: performRefresh
    intent: Refresh a saved list
    question: How do I force a saved list to refresh its records?
  - id: cancelRefresh
    intent: Cancel a saved list refresh
    question: How do I stop a saved list refresh that's in progress?
  - id: getListContents
    intent: Get the records in a saved list
    question: What records are in one of my saved lists?
  phrasing_ops: 10
  slug: folio-list-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The listConfiguration API from FOLIO — 1 operation(s) for listconfiguration.
  name: FOLIO List Configuration API
  phrasing_intents:
  - id: getListConfiguration
    intent: Get the list app configuration
    question: What configuration is the list app running with?
  phrasing_ops: 1
  slug: folio-listconfiguration-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The listExport API from FOLIO — 4 operation(s) for listexport.
  name: FOLIO List Export API
  phrasing_intents:
  - id: exportList
    intent: Export a list
    question: How do I export the items of a list?
  - id: getExportDetails
    intent: Check a list export's status
    question: Has my list export finished?
  - id: cancelExport
    intent: Cancel a list export
    question: Can I cancel a list export that is still running?
  - id: downloadList
    intent: Download a list export
    question: Where do I download the exported file of a list?
  phrasing_ops: 4
  slug: folio-listexport-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The listRelatedUsers API from FOLIO — 1 operation(s) for listrelatedusers.
  name: FOLIO List Related Users API
  phrasing_intents:
  - id: getRelatedUsers
    intent: List users related to a list
    question: Who are the users related to a list?
  phrasing_ops: 1
  slug: folio-listrelatedusers-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The loadable-roles API from FOLIO — 1 operation(s) for loadable-roles.
  name: FOLIO Loadable Roles API
  phrasing_intents:
  - id: findLoadableRoles
    intent: Find roles that can be loaded
    question: Which roles can I load into a realm?
  - id: upsertLoadableRole
    intent: Create or update a loadable role
    question: How do I create a role that can be loaded into a realm?
  phrasing_ops: 2
  slug: folio-loadable-roles-api
- description: The Locale API from FOLIO — 1 operation(s) for locale.
  name: FOLIO Locale API
  phrasing_intents:
  - id: getLocale
    intent: Get the tenant's locale settings
    question: What language, currency and timezone is my tenant set to?
  - id: setLocale
    intent: Set the tenant's locale settings
    question: How do I change the language and currency my tenant uses?
  phrasing_ops: 2
  slug: folio-locale-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The location-mappings API from FOLIO — 2 operation(s) for location-mappings.
  name: FOLIO Location Mappings API
  phrasing_intents:
  - id: getLocationMappingsByServerId
    intent: Get a central server's location mappings
    question: Which library locations map to Inn-Reach locations on a central server?
  - id: putLocationMappings
    intent: Replace a central server's location mappings
    question: How do I replace all library location mappings on a central server?
  - id: getLocationMappingsForAllLibrariesByServerId
    intent: Get location mappings for all libraries on a server
    question: What location mappings exist across every library on a central server?
  phrasing_ops: 3
  slug: folio-location-mappings-api
- baseURL: /inventory
  baseurl_source: spec
  description: The locations API from FOLIO — 15 operation(s) for locations.
  name: FOLIO Locations API
  phrasing_intents:
  - id: getLocations
    intent: List inventory locations
    question: Where are my library locations stocked?
  - id: getLocationById
    intent: Get an inventory location
    question: What are the details of one inventory location?
  - id: getInstitutionById
    intent: Get an inventory institution
    question: What are the details of one inventory institution?
  - id: getLibraryById
    intent: Get an inventory library
    question: What are the details of one inventory library?
  - id: getCampusById
    intent: Get an inventory campus
    question: What are the details of one inventory campus?
  - id: postInnReachLocation
    intent: Add an InnReach location
    question: How do I add a new location to InnReach?
  - id: getLocations
    intent: List InnReach locations
    question: What InnReach locations exist for library institutions?
  - id: getLocationsByLocationId
    intent: Get an InnReach location
    question: What are the details of one InnReach location?
  phrasing_ops: 34
  slug: folio-locations-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The logEvents API from FOLIO — 2 operation(s) for logevents.
  name: FOLIO Log Events API
  phrasing_intents:
  - id: getLogEvents
    intent: List authentication log events
    question: What login events were recorded in Keycloak?
  - id: saveLogEvent
    intent: Save an authentication log event
    question: How do I record a login event in the authn log?
  - id: deleteLogEvent
    intent: Delete an authentication log event
    question: Can I remove a single login event from the authn log?
  phrasing_ops: 3
  slug: folio-logevents-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The login API from FOLIO — 6 operation(s) for login.
  name: FOLIO Login API
  phrasing_intents:
  - id: login
    intent: Get a login token with username and password
    question: How do I log in to Folio with a username and password?
  - id: loginWithExpiry
    intent: Get an expiring refresh and access token
    question: Can I get a refresh token that expires after a set time?
  - id: refreshToken
    intent: Refresh the access token
    question: How do I get a new access token when the current one expires?
  - id: logout
    intent: Log out of the current device
    question: How do I log out of the device I'm on right now?
  - id: logoutAll
    intent: Log out of all devices
    question: How do I sign out of every device at once?
  - id: token
    intent: Get a login token from an authorization code
    question: How do I exchange an authorization code for a login token?
  phrasing_ops: 6
  slug: folio-login-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The loginAttempts API from FOLIO — 1 operation(s) for loginattempts.
  name: FOLIO Login Attempts API
  phrasing_intents:
  - id: getLoginAttempts
    intent: Get a user's login attempts
    question: How many failed login attempts has a user had?
  phrasing_ops: 1
  slug: folio-loginattempts-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Logs API from FOLIO — 1 operation(s) for logs.
  name: FOLIO Logs API
  phrasing_intents:
  - id: getErrorLogsByQuery
    intent: Search error logs
    question: How do I find the error logs that match a search query?
  phrasing_ops: 1
  slug: folio-logs-api
- baseURL: /asrService/asr/
  baseurl_source: spec
  description: The LookupAsrRequests API from FOLIO — 1 operation(s) for lookupasrrequests.
  name: FOLIO Lookup Asr Requests API
  phrasing_intents:
  - id: getAsrRequests
    intent: List lookup ASR requests
    question: What ASR requests have been sent to a remote storage configuration?
  phrasing_ops: 1
  slug: folio-lookupasrrequests-api
- baseURL: /asrService/asr/
  baseurl_source: spec
  description: The LookupNewAsrItems API from FOLIO — 1 operation(s) for lookupnewasritems.
  name: FOLIO Lookup New Asr Items API
  phrasing_intents:
  - id: getAsrItems
    intent: Look up new ASR items
    question: How do I find the new ASR items a library just added?
  phrasing_ops: 1
  slug: folio-lookupnewasritems-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The M-A-R-C-transformation-options-settings API from FOLIO — 2 operation(s) for m-a-r-c-transformation-options-settings.
  name: FOLIO M A R C Transformation Options Settings API
  phrasing_intents:
  - id: getMARCTransformationOptionsSettingsById
    intent: Get a central server's MARC transformation settings
    question: What MARC transformation options are configured for my central server?
  - id: updateMARCTransformationOptionsSettings
    intent: Update a central server's MARC transformation settings
    question: How do I change the MARC transformation options on a central server?
  - id: createMARCTransformationOptionsSettings
    intent: Create MARC transformation settings for a central server
    question: How do I add new MARC transformation options to a central server?
  - id: deleteMARCTransformationOptionsSettings
    intent: Delete a central server's MARC transformation settings
    question: Can I remove the MARC transformation options from a central server?
  - id: getAllMARCTransformationOptionsSettings
    intent: List MARC transformation options across central servers
    question: Which central servers have MARC transformation options configured?
  phrasing_ops: 5
  slug: folio-m-a-r-c-transformation-options-settings-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The M-A-R-C-transformation-records API from FOLIO — 1 operation(s) for m-a-r-c-transformation-records.
  name: FOLIO M A R C Transformation Records API
  phrasing_intents:
  - id: transformMARCRecord
    intent: Transform a MARC record by Id
    question: How do I transform a MARC record by its inventory instance Id?
  phrasing_ops: 1
  slug: folio-m-a-r-c-transformation-records-api
- description: The Mail API from FOLIO — 1 operation(s) for mail.
  name: FOLIO Mail API
  phrasing_intents:
  - id: saveMail
    intent: Send an email to create a print entry
    question: How do I add an email to the batch print queue?
  phrasing_ops: 1
  slug: folio-mail-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Mapping Profiles API from FOLIO — 2 operation(s) for mapping profiles.
  name: FOLIO Mapping Profiles API
  phrasing_intents:
  - id: getMappingProfiles
    intent: List data export mapping profiles
    question: Which mapping profiles are available for data export?
  - id: postMappingProfile
    intent: Create a data export mapping profile
    question: How do I upload a new mapping profile for data export?
  - id: getMappingProfileById
    intent: Get a data export mapping profile
    question: What transformations does a particular mapping profile use?
  - id: putMappingProfile
    intent: Update a data export mapping profile
    question: How do I change the output format of an existing mapping profile?
  - id: deleteMappingProfileById
    intent: Delete a data export mapping profile
    question: How do I remove a mapping profile I no longer use?
  phrasing_ops: 5
  slug: folio-mapping-profiles-api
- baseURL: /remote-storage/
  baseurl_source: spec
  description: The Mappings API from FOLIO — 2 operation(s) for mappings.
  name: FOLIO Mappings API
  phrasing_intents:
  - id: postMapping
    intent: Map a remote storage configuration to a location
    question: How do I map a remote storage configuration to a Folio location?
  - id: getMappings
    intent: List remote storage mappings
    question: Which remote storage mappings are configured for a storage configuration?
  - id: getMappingById
    intent: Get a remote storage mapping
    question: What remote storage configuration is a Folio location mapped to?
  - id: deleteMappingById
    intent: Remove a remote storage mapping
    question: How do I stop a Folio location from being mapped to a remote storage configuration?
  phrasing_ops: 4
  slug: folio-mappings-api
- description: MARC migration operations
  name: FOLIO Marc Migrations API
  phrasing_intents:
  - id: getMarcMigrations
    intent: List MARC migration operations
    question: Which MARC migration operations have been run in my tenant?
  - id: createMarcMigrations
    intent: Start a MARC migration operation
    question: How do I remap MARC records for authorities or instances?
  - id: retryMarcMigrations
    intent: Retry a failed MARC migration chunk
    question: Can I retry only the chunks of a migration that failed?
  - id: retrySaveMarcMigrations
    intent: Retry saving a migration's results
    question: What if saving the results of a MARC migration failed?
  - id: getMarcMigrationById
    intent: Get a MARC migration operation
    question: What is the status of a specific MARC migration?
  - id: saveMarcMigration
    intent: Save a migration's results
    question: How do I save the results of a completed MARC migration?
  - id: createErrorReport
    intent: Generate an error report for a migration
    question: Can I combine all errors from a migration into one report?
  - id: getMigrationErrors
    intent: List errors from a migration
    question: Which records failed in a MARC migration?
  phrasing_ops: 9
  slug: folio-marc-migrations-api
- baseURL: https://folio-edev-spitfire-diku.ci.folio.org
  baseurl_source: spec
  description: Operations for retrieving MARC field specifications
  name: FOLIO Marc Specifications API
  phrasing_intents:
  - id: getMarcSpecification
    intent: Get a MARC field specification
    question: What does a given MARC field tag mean for a record type?
  phrasing_ops: 1
  slug: folio-marc-specifications-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The material-type-mappings API from FOLIO — 2 operation(s) for material-type-mappings.
  name: FOLIO Material Type Mappings API
  phrasing_intents:
  - id: getMaterialTypeMappingsByServerId
    intent: List material type mappings for a central server
    question: Which material type mappings are configured for a central server?
  - id: postMaterialTypeMapping
    intent: Add a material type mapping to a server
    question: How do I map a material type to an item type on a central server?
  - id: updateMaterialTypeMappings
    intent: Replace all material type mappings for a server
    question: How do I overwrite every material type mapping on a central server at once?
  - id: getMaterialTypeMappingById
    intent: Get one material type mapping
    question: What material type mapping does a given mapping id refer to?
  - id: updateMaterialTypeMapping
    intent: Update one material type mapping
    question: How do I change an existing material type mapping?
  - id: deleteMaterialTypeMapping
    intent: Delete a material type mapping
    question: How do I remove a material type mapping from a central server?
  phrasing_ops: 6
  slug: folio-material-type-mappings-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The materializedViews API from FOLIO — 1 operation(s) for materializedviews.
  name: FOLIO Materialized Views API
  phrasing_intents:
  - id: refreshData
    intent: Refresh materialized views for a tenant
    question: How do I refresh materialized views and similar data for my tenant?
  phrasing_ops: 1
  slug: folio-materializedviews-api
- baseURL: /inventory
  baseurl_source: spec
  description: The materialTypes API from FOLIO — 2 operation(s) for materialtypes.
  name: FOLIO Material Types API
  phrasing_intents:
  - id: getMaterialTypes
    intent: List material types
    question: What material types are available for inventory?
  - id: getMaterialTypeById
    intent: Get a material type
    question: What are the details of one material type?
  phrasing_ops: 2
  slug: folio-materialtypes-api
- description: The mediatedBatchRequests API from FOLIO — 4 operation(s) for mediatedbatchrequests.
  name: FOLIO Mediated Batch Requests API
  phrasing_intents:
  - id: postBatchMediatedRequests
    intent: Submit a mediated batch request
    question: How do I request a batch of mediated requests for a patron?
  - id: getMediatedBatchRequestCollection
    intent: List mediated batch requests
    question: Which mediated batch requests have been submitted?
  - id: getMediatedBatchRequestById
    intent: Get a mediated batch request
    question: What is the status of one mediated batch request?
  - id: getMediatedBatchRequestDetailsByBatchId
    intent: List details of a mediated batch request
    question: Which item requests are in a mediated batch request?
  - id: getMediatedBatchRequestDetailsCollection
    intent: List mediated batch request details
    question: Can I list all mediated batch request details?
  phrasing_ops: 5
  slug: folio-mediatedbatchrequests-api
- description: The mediatedRequestsActions API from FOLIO — 4 operation(s) for mediatedrequestsactions.
  name: FOLIO Mediated Requests Actions API
  phrasing_intents:
  - id: confirmMediatedRequest
    intent: Confirm a mediated request
    question: How do I confirm a mediated request from a patron?
  - id: declineMediatedRequest
    intent: Decline a mediated request
    question: How do I decline a mediated request a patron made?
  - id: confirmItemArrival
    intent: Confirm an item arrived
    question: How do I record that a mediated item arrived?
  - id: sendItemInTransit
    intent: Send an item into transit
    question: How do I record that a mediated item is now in transit?
  phrasing_ops: 4
  slug: folio-mediatedrequestsactions-api
- description: The mediatedRequestsCrud API from FOLIO — 2 operation(s) for mediatedrequestscrud.
  name: FOLIO Mediated Requests Crud API
  phrasing_intents:
  - id: postMediatedRequest
    intent: Place a mediated request
    question: How do I place a mediated request for an item?
  - id: getMediatedRequestCollection
    intent: List mediated requests
    question: Which mediated requests are waiting in the queue?
  - id: getMediatedRequestById
    intent: Get a mediated request
    question: What is the status of one mediated request?
  - id: putMediatedRequestById
    intent: Update a mediated request
    question: Can I change the status of a mediated request?
  - id: deleteMediatedRequestById
    intent: Delete a mediated request
    question: How do I remove a mediated request?
  phrasing_ops: 5
  slug: folio-mediatedrequestscrud-api
- description: The mediatedRequestsLoans API from FOLIO — 5 operation(s) for mediatedrequestsloans.
  name: FOLIO Mediated Requests Loans API
  phrasing_intents:
  - id: checkOutByBarcode
    intent: Check out an item for a patron
    question: How do I check an item out to a patron through a proxy?
  - id: checkInByBarcode
    intent: Check in an item for a patron
    question: How do I check an item back in for a patron?
  - id: declareItemLost
    intent: Declare an item lost on a loan
    question: How do I mark an item as lost on a patron's loan?
  - id: claimItemReturned
    intent: Claim an item returned on a loan
    question: How do I record that a patron returned an item?
  - id: declareClaimedReturnedItemAsMissing
    intent: Declare a claimed returned item missing
    question: How do I mark an item as missing after it was claimed returned?
  phrasing_ops: 5
  slug: folio-mediatedrequestsloans-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The migration API from FOLIO — 5 operation(s) for migration.
  name: FOLIO Migration API
  phrasing_intents:
  - id: findMigrations
    intent: List permission migrations
    question: Which permission migrations have been run?
  - id: migratePermissions
    intent: Migrate permissions to Keycloak
    question: How do I move permissions from mod-permissions to Keycloak?
  - id: getMigration
    intent: Get a permission migration
    question: What status does a permission migration have?
  - id: deleteMigration
    intent: Delete a permission migration
    question: Can I delete a Keycloak permission migration?
  - id: getMigrationErrors
    intent: Get errors from a permission migration
    question: Which errors did a Keycloak permission migration job produce?
  - id: getMigrations
    intent: List user migrations
    question: Which user migrations have been run?
  - id: migrateUsers
    intent: Migrate users to Keycloak
    question: How do I move users from mod-users to Keycloak?
  - id: getUsersKeycloakMigrationsById
    intent: Get a user migration
    question: What status does a user migration have?
  phrasing_ops: 9
  slug: folio-migration-api
- baseURL: /inventory
  baseurl_source: spec
  description: The modesOfIssuance API from FOLIO — 1 operation(s) for modesofissuance.
  name: FOLIO Modes Of Issuance API
  phrasing_intents:
  - id: getModesOfIssuance
    intent: List modes of issuance
    question: What modes of issuance can I use for inventory?
  phrasing_ops: 1
  slug: folio-modesofissuance-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The module-bootstrap API from FOLIO — 2 operation(s) for module-bootstrap.
  name: FOLIO Module Bootstrap API
  phrasing_intents:
  - id: getModuleBootstrap
    intent: Get a module's bootstrap info
    question: How do I get the bootstrap information for a module?
  - id: getModuleIngressBootstrap
    intent: Get a module's own routes
    question: Which routes does a module expose to the outside?
  - id: getModuleEgressBootstrap
    intent: Get required and optional modules for a module
    question: Which modules does a module depend on, and which are optional?
  phrasing_ops: 3
  slug: folio-module-bootstrap-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The module-discovery API from FOLIO — 2 operation(s) for module-discovery.
  name: FOLIO Module Discovery API
  phrasing_intents:
  - id: searchModuleDiscovery
    intent: Search module discovery records
    question: How do I find module discovery records that match a CQL query?
  - id: createModuleDiscoveries
    intent: Create module discovery records in bulk
    question: Can I register several module discovery records at once?
  - id: getModuleDiscovery
    intent: Get a module's discovery record
    question: Where can I see the discovery record for one module?
  - id: createModuleDiscovery
    intent: Create a module discovery record
    question: How do I register discovery for a new module?
  - id: updateModuleDiscovery
    intent: Update a module's discovery record
    question: How do I change the location a module's discovery points to?
  - id: deleteModuleDiscovery
    intent: Delete a module's discovery record
    question: How do I remove a module's discovery record?
  phrasing_ops: 6
  slug: folio-module-discovery-api
- description: The multiItemBatchRequests API from FOLIO — 4 operation(s) for multiitembatchrequests.
  name: FOLIO Multi Item Batch Requests API
  phrasing_intents:
  - id: createBatchRequest
    intent: Submit a multi-item batch request
    question: How do I request many items at once for a patron?
  - id: getBatchRequestCollection
    intent: List multi-item batch requests
    question: Which multi-item batch requests have been submitted to the circulation BFF?
  - id: getBatchRequestById
    intent: Get a multi-item batch request
    question: What is the status of a multi-item batch request?
  - id: getMultiItemBatchRequestDetailsByBatchIdLegacy
    intent: Get batch request details (legacy endpoint)
    question: Is there an older endpoint that returns multi-item batch request details by batch ID?
  - id: getMultiItemBatchRequestDetailsByBatchId
    intent: Get multi-item batch request details
    question: Which items are in a multi-item batch request?
  phrasing_ops: 5
  slug: folio-multiitembatchrequests-api
- baseURL: /inventory
  baseurl_source: spec
  description: The natureOfContentTerms API from FOLIO — 1 operation(s) for natureofcontentterms.
  name: FOLIO Nature Of Content Terms API
  phrasing_intents:
  - id: getNatureOfContentTerms
    intent: List nature-of-content terms
    question: What nature-of-content terms can I use for inventory items?
  phrasing_ops: 1
  slug: folio-natureofcontentterms-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The node-entity-controller API from FOLIO — 2 operation(s) for node-entity-controller.
  name: FOLIO Node Entity Controller API
  phrasing_intents:
  - id: getCollectionResource-node-get
    intent: List nodes
    question: What nodes are registered in Folio?
  - id: postCollectionResource-node-post
    intent: Create a node
    question: How do I register a new node?
  - id: getItemResource-node-get
    intent: Get a node
    question: What does a particular node contain?
  - id: putItemResource-node-put
    intent: Replace a node
    question: How do I overwrite a node's name and description?
  - id: deleteItemResource-node-delete
    intent: Delete a node
    question: How do I remove a node?
  - id: patchItemResource-node-patch
    intent: Update a node
    question: Can I change just a node's description?
  phrasing_ops: 6
  slug: folio-node-entity-controller-api
- description: The note-types API from FOLIO — 2 operation(s) for note-types.
  name: FOLIO Note Types API
  phrasing_intents:
  - id: getNoteTypeCollection
    intent: List note types
    question: What note types are available for notes?
  - id: createNoteType
    intent: Create a note type
    question: How do I add a new note type?
  - id: getNoteType
    intent: Get a note type
    question: How do I look up one note type by ID?
  - id: updateNoteType
    intent: Update a note type
    question: How do I rename an existing note type?
  - id: deleteNoteType
    intent: Delete a note type
    question: How do I remove a note type?
  phrasing_ops: 5
  slug: folio-note-types-api
- description: The notes API from FOLIO — 4 operation(s) for notes.
  name: FOLIO Notes API
  phrasing_intents:
  - id: getNoteCollection
    intent: List notes
    question: How do I list all notes in FOLIO?
  - id: createNote
    intent: Create a note
    question: How do I create a note for a patron?
  - id: getNote
    intent: Get a note
    question: How do I read one note by ID?
  - id: updateNote
    intent: Update a note
    question: How do I edit an existing note?
  - id: deleteNote
    intent: Delete a note
    question: How do I delete a note?
  - id: updateLinks
    intent: Link notes to an object
    question: How do I attach notes to a patron or item?
  - id: getNoteCollectionByLink
    intent: List notes linked to an object
    question: Which notes are attached to a patron?
  phrasing_ops: 7
  slug: folio-notes-api
- baseURL: https://order-stub.com/
  baseurl_source: spec
  description: The Order Stub API from FOLIO — 1 operation(s) for order stub.
  name: FOLIO Order Stub API
  phrasing_intents:
  - id: getOrderStub
    intent: Get an order stub
    question: Can I fetch the stub record for an order?
  phrasing_ops: 1
  slug: folio-order-stub-api
- baseURL: /ebsconet/
  baseurl_source: spec
  description: The Orders API from FOLIO — 2 operation(s) for orders.
  name: FOLIO Orders API
  phrasing_intents:
  - id: getEbsconetOrderLine
    intent: Get one product order line
    question: How do I look up a single product order line by its line number?
  - id: putEbsconetOrderLine
    intent: Update a product order line
    question: Can I change the quantity or unit price of a product order line?
  - id: createMosaicOrder
    intent: Create an order from a template
    question: How do I create a new order using an order template?
  phrasing_ops: 3
  slug: folio-orders-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Organisations API from FOLIO — 4 operation(s) for organisations.
  name: FOLIO Organisations API
  phrasing_intents:
  - id: getOrgs
    intent: List ERM organisations
    question: Which organisations are set up in my ERM tenant?
  - id: getOrg
    intent: Get an ERM organisation
    question: What details are stored for one ERM organisation?
  - id: getLicensesOrg
    intent: List organisation records for licenses
    question: Which organisations have license records?
  - id: getLicensesOrgByOrgId
    intent: Get a license organisation
    question: What license record exists for a given organisation?
  phrasing_ops: 4
  slug: folio-organisations-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Packages API from FOLIO — 10 operation(s) for packages.
  name: FOLIO Packages API
  phrasing_intents:
  - id: getPackages
    intent: List ERM packages
    question: Which electronic packages are loaded into my ERM?
  - id: getPackage
    intent: Get an ERM package
    question: What coverage and lifecycle status does a specific package have?
  - id: putPackage
    intent: Update an ERM package
    question: How do I change the coverage dates on an existing package?
  - id: getPackageContent
    intent: List a package's content items
    question: Which journals and databases are included in a package?
  - id: getPackageContentSubset
    intent: List a package subset's content
    question: Can I see only the journals in one subset of a package?
  - id: getPackageIngressMetadata
    intent: Get a package's import metadata
    question: What source and import status does a package have?
  - id: postPackageimport
    intent: Import packages from JSON
    question: How do I bulk import packages from a JSON file?
  - id: getPackageSources
    intent: List package sources from agreements
    question: Which package sources have been used across all ERM packages?
  phrasing_ops: 11
  slug: folio-packages-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The paging-slip API from FOLIO — 1 operation(s) for paging-slip.
  name: FOLIO Paging Slip API
  phrasing_intents:
  - id: getPagingSlips
    intent: Get INN-Reach paging slips
    question: Which INN-Reach paging slips are available at a service point?
  phrasing_ops: 1
  slug: folio-paging-slip-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The paging-slip-template API from FOLIO — 2 operation(s) for paging-slip-template.
  name: FOLIO Paging Slip Template API
  phrasing_intents:
  - id: getPagingSlipTemplate
    intent: Get the paging slip template
    question: What does the current paging slip template look like?
  - id: updatePagingSlipTemplate
    intent: Update the paging slip template
    question: How do I change the text of the paging slip template?
  - id: getAllPagingSlipTemplates
    intent: List paging slip templates
    question: Which paging slip templates exist across all central servers?
  phrasing_ops: 3
  slug: folio-paging-slip-template-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Parties API from FOLIO — 2 operation(s) for parties.
  name: FOLIO Parties API
  phrasing_intents:
  - id: getParties
    intent: List parties in the open access party database
    question: How do I find the parties in the open access database?
  - id: postParty
    intent: Create a party record
    question: How do I add a researcher to the open access party database?
  - id: getParty
    intent: Get a party record
    question: What details are stored for one party?
  - id: putParty
    intent: Update a party record
    question: How do I change a party's email or phone number?
  - id: deleteParty
    intent: Delete a party record
    question: How do I remove a party from the open access database?
  phrasing_ops: 5
  slug: folio-parties-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The password API from FOLIO — 6 operation(s) for password.
  name: FOLIO Password API
  phrasing_intents:
  - id: validatePasswordRepeatability
    intent: Check if a password repeats one used before
    question: Can I check whether a user's proposed password repeats one they've used before?
  - id: resetPassword
    intent: Set a new password for a user
    question: How do I set a new password for a user after a reset action?
  - id: createResetPasswordAction
    intent: Save a password reset action
    question: How do I save a password reset action for a user?
  - id: getPasswordActionById
    intent: Get a password reset action
    question: How do I look up a password reset action by its id?
  - id: validatePassword
    intent: Validate a password for a user
    question: How do I validate a password against a user's record?
  - id: checkPassword
    intent: Check a username and password pair
    question: How do I check a username and password without a user id?
  phrasing_ops: 6
  slug: folio-password-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The password-reset API from FOLIO — 3 operation(s) for password-reset.
  name: FOLIO Password Reset API
  phrasing_intents:
  - id: passwordReset
    intent: Reset a user's password
    question: How do I set a new password for a user who forgot theirs?
  - id: generatePasswordResetLink
    intent: Send a password reset link
    question: How do I email a user a link to reset their password?
  - id: validatePasswordResetLink
    intent: Validate a password reset link
    question: How do I check that a password reset link is still valid?
  phrasing_ops: 3
  slug: folio-password-reset-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The patron-type-mapping API from FOLIO — 1 operation(s) for patron-type-mapping.
  name: FOLIO Patron Type Mapping API
  phrasing_intents:
  - id: getPatronTypeMappingsByServerId
    intent: List patron type mappings for a server
    question: Which patron type mappings are configured for a central server?
  - id: updatePatronTypeMappings
    intent: Update patron type mappings for a server
    question: How do I change the patron type mappings on a central server?
  phrasing_ops: 2
  slug: folio-patron-type-mapping-api
- baseURL: /
  baseurl_source: spec
  description: The PatronRequests API from FOLIO — 4 operation(s) for patronrequests.
  name: FOLIO Patron Requests API
  phrasing_intents:
  - id: openURL
    intent: Get a patron's OpenURL for an ILL request
    question: How do I generate an OpenURL so a patron can request an item through interlibrary loan?
  - id: agreeCopyright
    intent: Agree to copyright terms for a request
    question: How do I accept the copyright terms for a patron's interlibrary loan request?
  - id: fetchCopyright
    intent: Get copyright details for a request
    question: What copyright details are attached to a patron request?
  - id: viewDocument
    intent: View the document for a request
    question: How do I open the document a patron requested?
  phrasing_ops: 4
  slug: folio-patronrequests-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The PCIs API from FOLIO — 2 operation(s) for pcis.
  name: FOLIO PCIs API
  phrasing_intents:
  - id: getPcis
    intent: List package content items
    question: Which packages are included in an agreement?
  - id: getPci
    intent: Get a package content item
    question: What coverage and dates does one package content item have?
  - id: putPci
    intent: Update a package content item
    question: How do I change the access dates on a package content item?
  phrasing_ops: 3
  slug: folio-pcis-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The permissions-users API from FOLIO — 1 operation(s) for permissions-users.
  name: FOLIO Permissions Users API
  phrasing_intents:
  - id: getPermissionsUser
    intent: Get a user's permissions
    question: What permissions does a user have in Keycloak?
  phrasing_ops: 1
  slug: folio-permissions-users-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Platforms API from FOLIO — 2 operation(s) for platforms.
  name: FOLIO Platforms API
  phrasing_intents:
  - id: getPlatforms
    intent: List ERM platforms
    question: Which platforms are available in my ERM tenant?
  - id: getPlatform
    intent: Get an ERM platform
    question: What details are stored for one ERM platform?
  - id: putPlatform
    intent: Update an ERM platform
    question: How do I rename an existing ERM platform?
  phrasing_ops: 3
  slug: folio-platforms-api
- baseURL_template: /consortia/{consortiumId}/sharing
  baseurl_source: spec_template
  description: The Policies API from FOLIO — 4 operation(s) for policies.
  name: FOLIO Policies API
  phrasing_intents:
  - id: startSharingPolicy
    intent: Share a policy with a consortium
    question: How do I share a policy with a consortium?
  - id: findPolicies
    intent: Find sharing policies
    question: Which sharing policies are configured for my consortium?
  - id: deleteSharingPolicy
    intent: Stop sharing a policy with a consortium
    question: How do I stop sharing a policy with a consortium?
  - id: getPolicy
    intent: Get a policy
    question: What type and description does a policy have?
  - id: updatePolicy
    intent: Update a policy
    question: How do I change a policy's name or type?
  - id: deletePolicy
    intent: Delete a policy
    question: How do I delete a policy?
  - id: createPolicies
    intent: Create policies in bulk
    question: Can I create several policies at once?
  phrasing_ops: 7
  slug: folio-policies-api
- description: The Print API from FOLIO — 3 operation(s) for print.
  name: FOLIO Print API
  phrasing_intents:
  - id: getPrintEntries
    intent: List batch print entries
    question: Which documents are waiting to be printed in my batch?
  - id: deletePrintEntries
    intent: Delete several batch print entries
    question: How do I remove multiple documents from the batch at once?
  - id: postPrintEntry
    intent: Add a document to the batch
    question: How do I add a new document to the batch to be printed?
  - id: getPrintEntry
    intent: Get one batch print entry
    question: What content is in a specific batch print entry?
  - id: deletePrintEntry
    intent: Delete one batch print entry
    question: How do I take a single document out of the batch?
  - id: updatePrintEntry
    intent: Replace a batch print entry
    question: How do I change the content of a document already in the batch?
  - id: createBatch
    intent: Create a print batch
    question: How do I start printing a batch of labels or documents?
  phrasing_ops: 7
  slug: folio-print-api
- description: The profile API from FOLIO — 6 operation(s) for profile.
  name: FOLIO Profile API
  phrasing_intents:
  - id: getProfileById
    intent: Get a linked data profile
    question: How do I look up a linked data profile by its ID?
  - id: getProfileMetadataByResourceType
    intent: Get linked data profile metadata for a resource type
    question: What metadata is available for linked data profiles of a given resource type?
  - id: getPreferredProfileByResourceType
    intent: Get my preferred linked data profile for a resource type
    question: Which linked data profile is my preferred one for a resource type?
  - id: setPreferredProfile
    intent: Set my preferred linked data profile for a resource type
    question: How do I make a linked data profile my preferred one for a resource type?
  - id: deletePreferredProfile
    intent: Remove my preferred linked data profile for a resource type
    question: How do I stop a linked data profile from being my preferred one?
  - id: getAllProfileSettings
    intent: List all settings of a linked data profile
    question: What settings are configured on a linked data profile?
  - id: createProfileSettings
    intent: Create settings on a linked data profile
    question: How do I add new settings to a linked data profile?
  - id: getProfileSettings
    intent: Get one setting of a linked data profile
    question: How do I read a single setting on a linked data profile?
  phrasing_ops: 13
  slug: folio-profile-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The profile-controller API from FOLIO — 4 operation(s) for profile-controller.
  name: FOLIO Profile Controller API
  phrasing_intents:
  - id: listAllFormsOfMetadata
    intent: List all forms of metadata
    question: What kinds of metadata does the profile support?
  - id: descriptor
    intent: Describe the profile nodes
    question: What nodes does the profile contain?
  - id: descriptor_1
    intent: Describe the profile triggers
    question: What triggers are defined on the profile?
  - id: descriptor_2
    intent: Describe the profile workflows
    question: What workflows are defined on the profile?
  phrasing_ops: 4
  slug: folio-profile-controller-api
- baseURL: /remote-storage/
  baseurl_source: spec
  description: The Providers API from FOLIO — 1 operation(s) for providers.
  name: FOLIO Providers API
  phrasing_intents:
  - id: getProviders
    intent: List remote storage providers
    question: Which remote storage providers are available for my account?
  phrasing_ops: 1
  slug: folio-providers-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The proxy-descriptor API from FOLIO — 1 operation(s) for proxy-descriptor.
  name: FOLIO Proxy Descriptor API
  phrasing_intents:
  - id: pullDescriptors
    intent: Pull module descriptors from a remote repository
    question: How do I fetch module descriptors from a remote repository?
  phrasing_ops: 1
  slug: folio-proxy-descriptor-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The proxy-health API from FOLIO — 1 operation(s) for proxy-health.
  name: FOLIO Proxy Health API
  phrasing_intents:
  - id: getHealthStatus
    intent: Check the health of the proxy modules
    question: Is the Okapi proxy up and healthy?
  phrasing_ops: 1
  slug: folio-proxy-health-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The proxy-module API from FOLIO — 4 operation(s) for proxy-module.
  name: FOLIO Proxy Module API
  phrasing_intents:
  - id: announceModules
    intent: Announce several modules to the proxy
    question: How do I tell the proxy about a batch of new modules?
  - id: cleanupModules
    intent: Remove obsolete module snapshot descriptors
    question: How do I clean up old module snapshots the proxy no longer needs?
  - id: announceModule
    intent: Announce a single module to the proxy
    question: How do I register one new module with the proxy?
  - id: getAllModules
    intent: List modules available to the proxy
    question: Which modules does the proxy know about?
  - id: getModule
    intent: Get a module's descriptor
    question: What does the proxy know about a particular module?
  - id: deleteModule
    intent: Remove a module from the proxy
    question: How do I stop tenants from selecting a module by removing it from the proxy?
  phrasing_ops: 6
  slug: folio-proxy-module-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The proxy-tenant API from FOLIO — 2 operation(s) for proxy-tenant.
  name: FOLIO Proxy Tenant API
  phrasing_intents:
  - id: createTenant
    intent: Create a tenant
    question: How do I create a new tenant?
  - id: getAllTenants
    intent: List all tenants
    question: Which tenants exist in my Okapi tenant proxy?
  - id: getTenant
    intent: Get a tenant
    question: What are the details of one tenant?
  - id: updateTenant
    intent: Update a tenant
    question: How do I rename an existing tenant?
  - id: deleteTenant
    intent: Delete a tenant
    question: How do I remove a tenant?
  phrasing_ops: 5
  slug: folio-proxy-tenant-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The proxy-tenant-installation API from FOLIO — 3 operation(s) for proxy-tenant-installation.
  name: FOLIO Proxy Tenant Installation API
  phrasing_intents:
  - id: getAllInstallJobs
    intent: List a tenant's install and upgrade jobs
    question: Which modules are currently being installed or upgraded on my tenant?
  - id: deleteInstallJobs
    intent: Delete completed install jobs
    question: How do I clean up install jobs that have finished?
  - id: createInstallJob
    intent: Enable, disable or upgrade modules for a tenant
    question: How do I enable a new module for a tenant in one step?
  - id: getInstallJob
    intent: Check an install job's status
    question: Has my tenant module installation been applied yet?
  - id: deleteInstallJob
    intent: Delete an install job
    question: How do I remove a single install job?
  - id: createUpgradeJob
    intent: Upgrade all modules to their latest versions
    question: How do I upgrade every module in a tenant to its newest version?
  phrasing_ops: 6
  slug: folio-proxy-tenant-installation-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The proxy-tenant-interface API from FOLIO — 2 operation(s) for proxy-tenant-interface.
  name: FOLIO Proxy Tenant Interface API
  phrasing_intents:
  - id: getAllInterfaces
    intent: List the interfaces a tenant provides
    question: Which interfaces does a tenant provide?
  - id: getInterface
    intent: Look up one tenant interface
    question: What modules provide a given interface?
  phrasing_ops: 2
  slug: folio-proxy-tenant-interface-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The proxy-tenant-module API from FOLIO — 2 operation(s) for proxy-tenant-module.
  name: FOLIO Proxy Tenant Module API
  phrasing_intents:
  - id: enableTenantModule
    intent: Enable a module for a tenant
    question: How do I enable a new module for my tenant?
  - id: getAllTenantModules
    intent: List modules enabled for a tenant
    question: Which modules are enabled for my tenant?
  - id: disableTenantModules
    intent: Disable several modules for a tenant
    question: How do I disable multiple modules for a tenant at once?
  - id: getTenantModule
    intent: Look up one module on a tenant
    question: What is the status of a specific module on my tenant?
  - id: upgradeTenantModule
    intent: Upgrade a tenant module
    question: How do I upgrade a module on my tenant to a new version?
  - id: disableTenantModule
    intent: Disable one module on a tenant
    question: How do I disable a single module for my tenant?
  phrasing_ops: 6
  slug: folio-proxy-tenant-module-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The proxy-tenant-timer API from FOLIO — 2 operation(s) for proxy-tenant-timer.
  name: FOLIO Proxy Tenant Timer API
  phrasing_intents:
  - id: getAllTimers
    intent: List timers for a tenant
    question: What timers are configured for my tenant?
  - id: updateTimers
    intent: Update several timers for a tenant at once
    question: Can I change the schedule of many timers in one request?
  - id: getTimer
    intent: Get one timer for a tenant
    question: What schedule does a specific timer have?
  - id: updateTimer
    intent: Update one timer for a tenant
    question: How do I change the schedule of a single timer?
  phrasing_ops: 4
  slug: folio-proxy-tenant-timer-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The PTIs API from FOLIO — 2 operation(s) for ptis.
  name: FOLIO PTIs API
  phrasing_intents:
  - id: getPtis
    intent: List platform title instances
    question: Which platform title instances are available for my tenant?
  - id: getPti
    intent: Get a platform title instance
    question: What coverage and identifiers does one platform title instance have?
  - id: putPti
    intent: Update a platform title instance
    question: How do I change the coverage of a platform title instance?
  phrasing_ops: 3
  slug: folio-ptis-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Publication requests API from FOLIO — 2 operation(s) for publication requests.
  name: FOLIO Publication requests API
  phrasing_intents:
  - id: getPublicationRequests
    intent: List open access publication requests
    question: Which open access publication requests have been submitted?
  - id: postPublicationRequest
    intent: Submit an open access publication request
    question: How do I request open access for a book chapter or journal article?
  - id: getPublicationRequest
    intent: Get an open access publication request
    question: What are the details of one open access publication request?
  - id: putPublicationRequest
    intent: Update an open access publication request
    question: Can I change the status of an open access publication request?
  - id: deletePublicationRequest
    intent: Delete an open access publication request
    question: Can I delete an open access publication request?
  phrasing_ops: 5
  slug: folio-publication-requests-api
- baseURL_template: /consortia/{consortiumId}/
  baseurl_source: spec_template
  description: The Publications API from FOLIO — 3 operation(s) for publications.
  name: FOLIO Publications API
  phrasing_intents:
  - id: publishRequests
    intent: Publish a request to consortia tenants
    question: How do I send a publication request to several consortia tenants at once?
  - id: getPublicationDetails
    intent: Get a publication's details
    question: What are the details of a publication I sent?
  - id: deletePublicationById
    intent: Delete a publication
    question: How do I delete a publication I sent by mistake?
  - id: getPublicationResults
    intent: Get the results of a publication
    question: Did my publication request succeed for each tenant?
  phrasing_ops: 4
  slug: folio-publications-api
- baseURL: https://folio-etesting-snapshot-kong.ci.folio.org/
  baseurl_source: spec
  description: The purgeQuery API from FOLIO — 1 operation(s) for purgequery.
  name: FOLIO Purge Query API
  phrasing_intents:
  - id: deleteOldQueries
    intent: Delete old queries
    question: How do I purge queries that are older than the configured age?
  phrasing_ops: 1
  slug: folio-purgequery-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Quick Export API from FOLIO — 1 operation(s) for quick export.
  name: FOLIO Quick Export API
  phrasing_intents:
  - id: postDataExportQuickExport
    intent: Start a quick export of records
    question: How do I kick off a quick export of records by UUID?
  phrasing_ops: 1
  slug: folio-quick-export-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The ramls-controller API from FOLIO — 1 operation(s) for ramls-controller.
  name: FOLIO Ramls Controller API
  phrasing_intents:
  - id: getRamls
    intent: Get RAML files from the RAML controller
    question: Where can I fetch the RAML files exposed by the RAML controller?
  phrasing_ops: 1
  slug: folio-ramls-controller-api
- description: The Reading Room API from FOLIO — 4 operation(s) for reading room.
  name: FOLIO Reading Room API
  phrasing_intents:
  - id: getReadingRoomsByCqlQuery
    intent: Find reading rooms with a CQL query
    question: Which reading rooms match a CQL search?
  - id: createReadingRoom
    intent: Create a reading room
    question: How do I create a new reading room?
  - id: updateReadingRoomById
    intent: Update a reading room
    question: How do I change an existing reading room's name or service points?
  - id: deleteReadingRoomById
    intent: Delete a reading room
    question: How do I delete a reading room?
  - id: createAccessLog
    intent: Log a user's access to a reading room
    question: How do I record that a user was allowed or denied access to a reading room?
  - id: getAccessLogsByCqlQuery
    intent: Find reading room access logs with a CQL query
    question: Which access log entries match a CQL search?
  phrasing_ops: 6
  slug: folio-reading-room-api
- description: The Reading Room Patron Permission API from FOLIO — 1 operation(s) for reading room patron permission.
  name: FOLIO Reading Room Patron Permission API
  phrasing_intents:
  - id: getPatronPermissionsByUserId
    intent: Get a patron's reading room permissions
    question: Which reading room permissions does a patron have?
  - id: UpdatePatronReadingRoomPermission
    intent: Update a patron's reading room permissions
    question: How do I change a patron's reading room access?
  phrasing_ops: 2
  slug: folio-reading-room-patron-permission-api
- baseURL: https://folio-edev-spitfire-diku.ci.folio.org
  baseurl_source: spec
  description: Operations for managing MARC records
  name: FOLIO Records Editor API
  phrasing_intents:
  - id: getRecordByExternalId
    intent: Get a MARC record by external ID
    question: How do I find the MARC record linked to a given external entity UUID?
  - id: createNewRecord
    intent: Create a new MARC record
    question: How do I create a new MARC record from scratch?
  - id: updateRecord
    intent: Update an existing MARC record
    question: How do I edit an existing MARC record?
  - id: suggestLinks
    intent: Suggest authority links for a MARC record
    question: How can I get authority links suggested for a MARC record?
  - id: validateRecord
    intent: Validate a MARC record
    question: How do I check a MARC record against the rules?
  phrasing_ops: 5
  slug: folio-records-editor-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Reference data API from FOLIO — 9 operation(s) for reference data.
  name: FOLIO Reference data API
  phrasing_intents:
  - id: getRefdataCategories
    intent: List reference data categories
    question: What reference data categories are defined for my tenant?
  - id: postRefdataCategory
    intent: Create an ERM reference data category
    question: How do I add a new reference data category to ERM?
  - id: getRefdataCategory
    intent: Get an ERM reference data category
    question: What values does a specific ERM reference data category contain?
  - id: putRefdataCategory
    intent: Update an ERM reference data category
    question: How do I change the values of an ERM reference data category?
  - id: deleteRefdataCategory
    intent: Delete an ERM reference data category
    question: How do I remove an ERM reference data category?
  - id: getRefdataValuesForProperty
    intent: List ERM reference data values for a property
    question: What values can an ERM subscription agreement status take?
  - id: getLicensesRefdata
    intent: List reference data categories for licenses
    question: What reference data categories exist for licenses?
  - id: postLicensesRefdata
    intent: Create a license reference data category
    question: How do I add a new reference data category to licenses?
  phrasing_ops: 18
  slug: folio-reference-data-api
- description: The Refresh Presigned Url API from FOLIO — 1 operation(s) for refresh presigned url.
  name: FOLIO Refresh Presigned Url API
  phrasing_intents:
  - id: getRefreshedPresignedUrl
    intent: Get a presigned URL for an export file
    question: How do I get a presigned URL to download an export file?
  phrasing_ops: 1
  slug: folio-refresh-presigned-url-api
- description: The RefreshShadowLocations API from FOLIO — 1 operation(s) for refreshshadowlocations.
  name: FOLIO Refresh Shadow Locations API
  phrasing_intents:
  - id: refreshShadowLocation
    intent: Refresh shadow location records
    question: How do I refresh the shadow location records for agencies?
  phrasing_ops: 1
  slug: folio-refreshshadowlocations-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The reinstall API from FOLIO — 2 operation(s) for reinstall.
  name: FOLIO Reinstall API
  phrasing_intents:
  - id: appReinstall
    intent: Reinstall a tenant's applications
    question: How do I reinstall all modules of an application for a tenant?
  - id: moduleReinstall
    intent: Reinstall modules for a tenant
    question: How do I reinstall modules for a tenant that were already installed?
  phrasing_ops: 2
  slug: folio-reinstall-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Related Users API from FOLIO — 1 operation(s) for related users.
  name: FOLIO Related Users API
  phrasing_intents:
  - id: getRelatedUsers
    intent: List users who started exports
    question: Which users have ever started an export?
  phrasing_ops: 1
  slug: folio-related-users-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Remote Knowledge Bases API from FOLIO — 2 operation(s) for remote knowledge bases.
  name: FOLIO Remote Knowledge Bases API
  phrasing_intents:
  - id: getKbs
    intent: List remote knowledge bases
    question: Which knowledge bases are configured for remote harvesting?
  - id: postKb
    intent: Create a remote knowledge base
    question: How do I add a new knowledge base for harvesting?
  - id: getKb
    intent: Get a remote knowledge base
    question: What URI and type does a specific remote knowledge base have?
  - id: putKb
    intent: Update a remote knowledge base
    question: Can I rename an existing remote knowledge base?
  - id: deleteKb
    intent: Delete a remote knowledge base
    question: How do I remove a remote knowledge base?
  phrasing_ops: 5
  slug: folio-remote-knowledge-bases-api
- baseURL: /
  baseurl_source: spec
  description: The RemoteAction API from FOLIO — 1 operation(s) for remoteaction.
  name: FOLIO Remote Action API
  phrasing_intents:
  - id: perform
    intent: Perform a remote action
    question: How do I trigger a remote action on the ILL service?
  phrasing_ops: 1
  slug: folio-remoteaction-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Reports API from FOLIO — 3 operation(s) for reports.
  name: FOLIO Reports API
  phrasing_intents:
  - id: getOpenApcChargesReport
    intent: Get an open-access charges report
    question: Can I get a CSV of open-access article processing charges for a payment period?
  - id: getOpenApcBpcReport
    intent: Get a book processing charges report
    question: Can I pull a CSV of book processing charges for a payment period?
  - id: getOpenApcTransformativeAgreementReport
    intent: Get a transformative agreement report
    question: Can I get a CSV of transformative agreement charges for one agreement?
  phrasing_ops: 3
  slug: folio-reports-api
- baseURL: /caiasoftService/
  baseurl_source: spec
  description: The RequestBarcodes API from FOLIO — 1 operation(s) for requestbarcodes.
  name: FOLIO Request Barcodes API
  phrasing_intents:
  - id: returnItemByBarcode
    intent: Return an item by its barcode
    question: How do I return a book by its barcode?
  phrasing_ops: 1
  slug: folio-requestbarcodes-api
- baseURL: /caiasoftService/
  baseurl_source: spec
  description: The Requests API from FOLIO — 1 operation(s) for requests.
  name: FOLIO Requests API
  phrasing_intents:
  - id: checkInByHoldId
    intent: Check in a request by hold id
    question: How do I check in a request using its hold id?
  phrasing_ops: 1
  slug: folio-requests-api
- description: The resource API from FOLIO — 8 operation(s) for resource.
  name: FOLIO Resource API
  phrasing_intents:
  - id: createResource
    intent: Create a linked data resource
    question: How do I create a linked data resource from a MARC record?
  - id: getResourceById
    intent: Get a linked data resource
    question: What does a linked data resource record contain?
  - id: updateResource
    intent: Update a linked data resource
    question: How do I update an existing linked data resource?
  - id: deleteResource
    intent: Delete a linked data resource
    question: How do I delete a linked data resource?
  - id: getResourceMarcViewById
    intent: Get a linked data resource as MARC
    question: Can I export a linked data resource as MARC?
  - id: exportInstanceToRdf
    intent: Export a linked data instance to RDF
    question: How do I export a linked data instance as RDF?
  - id: getResourceIdByResourceInventoryId
    intent: Find a linked data resource by inventory id
    question: How do I find the linked data id for an inventory item?
  - id: checkMarcBibImportableToGraph
    intent: Check if a MARC bib can be imported
    question: Can a MARC bibliographic record be imported into the linked data graph?
  phrasing_ops: 10
  slug: folio-resource-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Resources API from FOLIO — 15 operation(s) for resources.
  name: FOLIO Resources API
  phrasing_intents:
  - id: getResources
    intent: List all electronic resource records
    question: Which electronic resources are in the ERM for my tenant?
  - id: getResource
    intent: Get one ERM resource
    question: What are the details of a single ERM resource?
  - id: getElectronicResources
    intent: List electronic resources
    question: What electronic resources are available in the ERM?
  - id: getResourceEntitlementOptions
    intent: List entitlement options for a resource
    question: What entitlement options exist for a given electronic resource?
  - id: getResourceStaticEntitlementOptions
    intent: List pre-resolved entitlement options for a resource
    question: Can I get entitlement options that were resolved before the request?
  - id: getResourceEntitlements
    intent: List entitlements for a resource
    question: Which entitlements are attached to a given electronic resource?
  - id: getResourceRelatedEntitlements
    intent: List entitlements related to a resource
    question: What entitlements are related to a given electronic resource?
  - id: markPackageResourcesForDelete
    intent: Mark package resources for deletion
    question: How do I prepare a set of package resources for deletion?
  phrasing_ops: 15
  slug: folio-resources-api
- baseURL: /remote-storage/
  baseurl_source: spec
  description: The Retrievals API from FOLIO — 3 operation(s) for retrievals.
  name: FOLIO Retrievals API
  phrasing_intents:
  - id: getRetrievals
    intent: List retrieval queue records
    question: Which items are still waiting to be retrieved from remote storage?
  - id: setRetrievedById
    intent: Mark a retrieval as retrieved by id
    question: How do I mark a retrieval record as retrieved using its id?
  - id: setRetrievedByBarcode
    intent: Mark a retrieval as retrieved by barcode
    question: Can I mark an item as retrieved using its barcode?
  phrasing_ops: 3
  slug: folio-retrievals-api
- baseURL: /remote-storage/
  baseurl_source: spec
  description: The Retrieve API from FOLIO — 2 operation(s) for retrieve.
  name: FOLIO Retrieve API
  phrasing_intents:
  - id: checkInItemByBarcodeWithRemoteStorageConfigurationId
    intent: Check in an item by barcode
    question: How do I return a loaned item to the library using its barcode?
  - id: checkInItemByHoldIdWithRemoteStorageConfigurationId
    intent: Check an item back in using a hold id
    question: How do I return the item I held on a remote storage configuration?
  phrasing_ops: 2
  slug: folio-retrieve-api
- baseURL: /remote-storage/
  baseurl_source: spec
  description: The Return API from FOLIO — 1 operation(s) for return.
  name: FOLIO Return API
  phrasing_intents:
  - id: returnItemByBarcode
    intent: Check in an item by barcode
    question: How do I check in a returned book by its barcode?
  phrasing_ops: 1
  slug: folio-return-api
- baseURL_template: /consortia/{consortiumId}/sharing
  baseurl_source: spec_template
  description: The role-capabilities API from FOLIO — 2 operation(s) for role-capabilities.
  name: FOLIO Role Capabilities API
  phrasing_intents:
  - id: startSharingRoleCapabilities
    intent: Start sharing a role's capabilities
    question: How do I share a role's capabilities with consortia tenants?
  - id: deleteSharingRoleCapabilities
    intent: Stop sharing a role's capabilities
    question: How do I stop sharing a role's capabilities with consortia tenants?
  phrasing_ops: 2
  slug: folio-role-capabilities-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The role-capability API from FOLIO — 2 operation(s) for role-capability.
  name: FOLIO Role Capability API
  phrasing_intents:
  - id: createRoleCapabilities
    intent: Assign capabilities to a role
    question: How do I give a role a new capability?
  - id: getRoleCapabilities
    intent: List role-capability associations
    question: Which capabilities are assigned to a given role?
  - id: findCapabilitiesByRoleId
    intent: List a role's capabilities
    question: What capabilities does a particular role have?
  - id: updateRoleCapabilities
    intent: Replace a role's capabilities
    question: How do I replace all capabilities on a role?
  - id: deleteRoleCapabilities
    intent: Remove all capabilities from a role
    question: How do I strip every capability from a role?
  phrasing_ops: 5
  slug: folio-role-capability-api
- baseURL_template: /consortia/{consortiumId}/sharing
  baseurl_source: spec_template
  description: The role-capability-set API from FOLIO — 3 operation(s) for role-capability-set.
  name: FOLIO Role Capability Set API
  phrasing_intents:
  - id: startSharingRoleCapabilitySets
    intent: Share a role's capability sets with a consortium
    question: How do I share a role's capability sets with a consortium?
  - id: getRoleCapabilitySets
    intent: List role capability sets
    question: Which sets of capabilities are assigned to roles across my consortia?
  - id: deleteSharingRoleCapabilitySets
    intent: Remove capability sets sharing from a role
    question: How do I stop sharing a set of capabilities across consortia tenants for a role?
  - id: getCapabilitySetsByRoleId
    intent: List a role's capability sets
    question: Which capability sets are assigned to a given role?
  - id: updateRoleCapabilitySets
    intent: Replace a role's capability sets
    question: How do I change which capability sets a role has?
  - id: deleteRoleCapabilitySets
    intent: Remove all capability sets from a role
    question: Can I clear every capability set from a role?
  phrasing_ops: 6
  slug: folio-role-capability-set-api
- baseURL_template: /consortia/{consortiumId}/sharing
  baseurl_source: spec_template
  description: The roles API from FOLIO — 4 operation(s) for roles.
  name: FOLIO Roles API
  phrasing_intents:
  - id: startSharingRole
    intent: Share a role with a consortium
    question: How do I share a role with a consortium?
  - id: findRoles
    intent: Search roles across consortia
    question: How do I find roles shared across consortia?
  - id: deleteSharingRole
    intent: Delete a sharing role
    question: How do I delete a sharing role record?
  - id: getRole
    intent: Get a role
    question: What is the name and type of a role?
  - id: updateRole
    intent: Update a role
    question: How do I rename a role?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role?
  - id: createRoles
    intent: Create roles in bulk
    question: How do I create several roles at once?
  phrasing_ops: 7
  slug: folio-roles-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The roles-users API from FOLIO — 2 operation(s) for roles-users.
  name: FOLIO Roles Users API
  phrasing_intents:
  - id: assignRolesToUser
    intent: Assign roles to a user
    question: How do I give a user a new role?
  - id: findUserRoles
    intent: Search user-role assignments
    question: Which roles are assigned to a given user?
  - id: getUserRoles
    intent: Get the roles assigned to a user
    question: What roles does a particular user have?
  - id: updateUserRoles
    intent: Replace a user's roles
    question: How do I replace all of a user's roles with a new set?
  - id: deleteUserRoles
    intent: Remove a user's roles
    question: How do I remove all roles from a user?
  phrasing_ops: 5
  slug: folio-roles-users-api
- description: The RTAC API from FOLIO — 10 operation(s) for rtac.
  name: FOLIO RTAC API
  phrasing_intents:
  - id: getInstanceRtac
    intent: Get RTAC holdings for one instance
    question: What RTAC holdings are cached for a single course instance?
  - id: getBatchRtac
    intent: Get RTAC info for several instances
    question: Can I get RTAC records for a list of instance IDs in one request?
  - id: searchRtacCacheHoldings
    intent: Search cached RTAC holdings
    question: Can I search cached RTAC holdings by keyword?
  - id: getRtacCacheHoldingsById
    intent: Retrieve cached RTAC holdings for one instance
    question: How do I retrieve the cached RTAC holdings for a single course instance?
  - id: postRtacCacheBatchHoldings
    intent: Retrieve cached RTAC holdings in bulk
    question: Can I fetch cached RTAC holdings for many instances in a single request?
  - id: getRtacCacheById
    intent: Browse cached RTAC holdings for one instance
    question: How do I browse cached RTAC holdings for a course instance?
  - id: postRtacCacheInvalidate
    intent: Invalidate cached RTAC holdings for instances
    question: Can I clear the cached RTAC holdings for specific course instances?
  - id: postRtacCacheInvalidateAll
    intent: Invalidate all cached RTAC holdings
    question: Can I clear every cached RTAC entry at once?
  phrasing_ops: 11
  slug: folio-rtac-api
- baseURL: /tenant/
  baseurl_source: spec
  description: The Rules API from FOLIO — 2 operation(s) for rules.
  name: FOLIO Rules API
  phrasing_intents:
  - id: getTenantRules
    intent: List a tenant's validation rules
    question: What password validation rules are configured for my tenant?
  - id: postTenantRules
    intent: Add a tenant validation rule
    question: How do I add a new password rule to my tenant?
  - id: putTenantRule
    intent: Enable, disable or change a tenant rule
    question: How do I turn a tenant rule on or off?
  - id: getTenantRuleById
    intent: Get one tenant rule
    question: What does a specific tenant rule contain?
  phrasing_ops: 4
  slug: folio-rules-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The Scheduler API from FOLIO — 2 operation(s) for scheduler.
  name: FOLIO Scheduler API
  phrasing_intents:
  - id: getSchedulerTimers
    intent: List scheduled timers
    question: Which timers are scheduled in Folio?
  - id: createSchedulerTimers
    intent: Schedule a timer for a module
    question: How do I schedule a recurring task for a module?
  - id: getSchedulerTimerById
    intent: Get a scheduled timer
    question: What is configured on one scheduled timer?
  - id: updateSchedulerTimerById
    intent: Update a scheduled timer
    question: Can I change the schedule of an existing timer?
  - id: deleteSchedulerTimerById
    intent: Delete a scheduled timer
    question: How do I remove a scheduled timer?
  phrasing_ops: 5
  slug: folio-scheduler-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides endpoints to search for records (e.g., instances, authorities) using CQL (Contextual Query Language) queries. Supports various search options and retrieval of search results.
  name: FOLIO Search API
  phrasing_intents:
  - id: searchInstances
    intent: Search library catalog instances
    question: How do I find library catalog records matching a CQL query?
  - id: searchAuthorities
    intent: Search authority records
    question: How do I look up authority records by keyword?
  - id: searchLinkedDataWorks
    intent: Search linked data works
    question: How do I search linked data works for a keyword?
  - id: searchLinkedDataHubs
    intent: Search linked data hubs
    question: How do I find linked data hubs for a keyword?
  - id: searchLinkedDataAuthorities
    intent: Search linked data authorities
    question: How do I search linked data authority records?
  phrasing_ops: 5
  slug: folio-search-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides endpoints to search for consolidated records (e.g., holdings, items) across multiple institutions or libraries within a consortium.
  name: FOLIO Search Consortium API
  phrasing_intents:
  - id: getConsortiumHoldings
    intent: List consortium holdings
    question: Where are the copies of a particular title across the consortium?
  - id: getConsortiumItems
    intent: List consortium items
    question: Which items are on the shelves of a consortium library?
  - id: getConsortiumLocations
    intent: List consortium locations
    question: What locations are in the consortium?
  - id: getConsortiumCampuses
    intent: List consortium campuses
    question: Which campuses are in the consortium?
  - id: getConsortiumLibraries
    intent: List libraries in the consortium
    question: Which libraries are part of the consortium?
  - id: getConsortiumInstitutions
    intent: List consortium institutions
    question: What institutions are in the consortium?
  - id: fetchConsortiumBatchItems
    intent: Fetch consortium items by identifier
    question: Can I look up several items by barcode at once?
  - id: fetchConsortiumBatchHoldings
    intent: Fetch consortium holdings by identifier
    question: Can I look up several holdings by instance at once?
  phrasing_ops: 10
  slug: folio-search-consortium-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides endpoints to retrieve record IDs by CQL queries, without returning the full record data.
  name: FOLIO Search Resources IDs API
  phrasing_intents:
  - id: getIdsJob
    intent: Get a resource ID job
    question: How do I check the status of a resource ID stream job?
  - id: submitIdsJob
    intent: Stream resource IDs with a CQL query
    question: How do I start streaming resource IDs for a CQL query?
  - id: getResourceIds
    intent: Get the resource IDs from a job
    question: What resource IDs came back from my job?
  phrasing_ops: 3
  slug: folio-search-resources-ids-api
- baseURL_template: /consortia/{consortiumId}/
  baseurl_source: spec_template
  description: The Self API from FOLIO — 1 operation(s) for self.
  name: FOLIO Self API
  phrasing_intents:
  - id: getUserTenantsForCurrentUser
    intent: List the user's tenants
    question: Which tenants does the logged-in user belong to?
  phrasing_ops: 1
  slug: folio-self-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Serials Management API from FOLIO — 20 operation(s) for serials management.
  name: FOLIO Serials Management API
  phrasing_intents:
  - id: getLocales
    intent: List locales for serials management
    question: Which locales are available for serials management?
  - id: getRefData
    intent: List reference data categories and values
    question: What reference data categories and values are available?
  - id: createRefData
    intent: Create a reference data category
    question: How do I add a new reference data category?
  - id: getRefDataCategory
    intent: Get a reference data category
    question: What values does a reference data category contain?
  - id: putRefDataCategory
    intent: Update a reference data category
    question: How do I change the values of an existing reference data category?
  - id: deleteRefDataCategory
    intent: Delete a reference data category
    question: How do I delete a reference data category?
  - id: getReferenceDataPropertybyDomainandField
    intent: Get a reference data property
    question: What is the value of a property in a reference data category?
  - id: getSerials
    intent: List serial records
    question: Which serial records are in the serials management system?
  phrasing_ops: 31
  slug: folio-serials-management-api
- baseURL_template: https://folio-{environment}.ci.folio.org
  baseurl_source: spec_template
  description: Manage service points.
  name: FOLIO Service Points API
  phrasing_intents:
  - id: deleteServicePoints
    intent: Delete all service points
    question: How do I clear every service point record?
  - id: getServicePoints
    intent: List service points
    question: Which service points are configured in my library?
  - id: createServicePoint
    intent: Create a service point
    question: How do I add a new service point for holds and checkouts?
  - id: deleteServicePointById
    intent: Delete a service point
    question: How do I remove one service point?
  - id: getServicePointById
    intent: Get a service point
    question: What are the details of one service point?
  - id: updateServicePointById
    intent: Update a service point
    question: How do I change the code or display name of an existing service point?
  phrasing_ops: 6
  slug: folio-service-points-api
- baseURL_template: https://folio-{environment}.ci.folio.org
  baseurl_source: spec_template
  description: Manage service points users.
  name: FOLIO Service Points Users API
  phrasing_intents:
  - id: deleteServicePointsUsers
    intent: Clear all service points user records
    question: Can I wipe every user's service point assignment at once?
  - id: getServicePointsUsers
    intent: List users assigned to service points
    question: Which staff users are assigned to service points?
  - id: createServicePointsUser
    intent: Assign a user to service points
    question: How do I give a staff member access to several service points?
  - id: deleteServicePointsUserById
    intent: Remove a service points user
    question: How do I remove one user's service point assignments?
  - id: getServicePointsUserById
    intent: Get one service points user
    question: What service points is a particular user assigned to?
  - id: updateServicePointsUserById
    intent: Change a service points user's assignments
    question: How do I change the service points a user is allowed to work at?
  phrasing_ops: 6
  slug: folio-service-points-users-api
- baseURL: /inventory
  baseurl_source: spec
  description: The servicePoints API from FOLIO — 1 operation(s) for servicepoints.
  name: FOLIO Service Points API
  phrasing_intents:
  - id: getServicePoints
    intent: List inventory service points
    question: Which service points are available for inventory operations?
  phrasing_ops: 1
  slug: folio-servicepoints-api
- description: The setting API from FOLIO — 2 operation(s) for setting.
  name: FOLIO Setting API
  phrasing_intents:
  - id: findDcbSettings
    intent: Search DCB settings
    question: How do I find the settings a module uses for digital cash payments?
  - id: createDcbSetting
    intent: Create a DCB setting
    question: How do I add a new setting for a module?
  - id: getDcbSettingById
    intent: Get a DCB setting
    question: What value does a particular DCB setting hold?
  - id: updateDcbSettingById
    intent: Update a DCB setting
    question: How do I change an existing DCB setting?
  - id: deleteDcbSettingById
    intent: Delete a DCB setting
    question: How do I remove a DCB setting?
  phrasing_ops: 5
  slug: folio-setting-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Settings API from FOLIO — 11 operation(s) for settings.
  name: FOLIO Settings API
  phrasing_intents:
  - id: getAppSettings
    intent: List application settings
    question: What application settings are configured for my tenant?
  - id: postAppSetting
    intent: Create an application setting
    question: How do I add a new application setting like a license key?
  - id: getAppSetting
    intent: Get an application setting
    question: What value is stored in a specific application setting?
  - id: putAppSetting
    intent: Update an application setting
    question: How do I change the value of an existing application setting?
  - id: deleteAppSetting
    intent: Delete an application setting
    question: How do I remove an application setting I no longer need?
  - id: startSharingSetting
    intent: Start sharing settings with a consortium
    question: How do I share my application settings with a consortium?
  - id: deleteSharingSetting
    intent: Stop sharing settings with a consortium
    question: How do I stop sharing settings with a consortium?
  - id: getLicensesSettingsAppSettings
    intent: List license module settings
    question: What settings are configured for the licenses module?
  phrasing_ops: 23
  slug: folio-settings-api
- description: The Shared Inventory Batch Upsert Matchkey API from FOLIO — 1 operation(s) for shared inventory batch upsert matchkey.
  name: FOLIO Shared Inventory Batch Upsert Matchkey API
  phrasing_intents:
  - id: batchUpsertByMatchkey
    intent: Upsert shared inventory by matchkey
    question: How do I update shared inventory records using a matchkey?
  phrasing_ops: 1
  slug: folio-shared-inventory-batch-upsert-matchkey-api
- description: The Shared Inventory Upsert Matchkey API from FOLIO — 2 operation(s) for shared inventory upsert matchkey.
  name: FOLIO Shared Inventory Upsert Matchkey API
  phrasing_intents:
  - id: upsertByMatchkey
    intent: Upsert a shared inventory instance by match key
    question: How do I add or update a shared inventory record using its match key?
  - id: sharedIndexDeletion
    intent: Delete a shared inventory record
    question: How do I remove a library's contribution from a shared instance?
  - id: getSharedInstance
    intent: Get a shared inventory instance
    question: How do I fetch a shared instance by its ID?
  phrasing_ops: 3
  slug: folio-shared-inventory-upsert-matchkey-api
- baseURL: /inventory
  baseurl_source: spec
  description: The sourceRecords API from FOLIO — 1 operation(s) for sourcerecords.
  name: FOLIO Source Records API
  phrasing_intents:
  - id: getSourceRecords
    intent: Get a source record by instance id
    question: How do I fetch a source record from mod-source-record-storage by its instance id?
  phrasing_ops: 1
  slug: folio-sourcerecords-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides API for managing specifications.
  name: FOLIO Specification Storage API
  phrasing_intents:
  - id: getSpecifications
    intent: List specification templates
    question: What record specification templates are available?
  - id: getSpecification
    intent: Get a specification template
    question: What does one record specification template define?
  - id: syncSpecification
    intent: Reset a specification to defaults
    question: How do I discard all my changes to a specification?
  - id: getSpecificationRules
    intent: List enabled and disabled rules of a specification
    question: Which validation rules are on or off for a specification?
  - id: toggleSpecificationRule
    intent: Enable or disable a specification rule
    question: How do I turn a validation rule on or off for a specification?
  - id: getSpecificationFields
    intent: List field definitions in a specification
    question: Which fields are defined in a record specification?
  - id: createSpecificationLocalField
    intent: Add a local field to a specification
    question: How do I add a custom field to a record specification?
  phrasing_ops: 7
  slug: folio-specification-storage-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides API for managing specification fields.
  name: FOLIO Specification Storage Fields API
  phrasing_intents:
  - id: deleteField
    intent: Delete a field definition
    question: How do I remove a field definition I no longer use?
  - id: updateField
    intent: Update a field definition
    question: How do I change the label or help URL of a field definition?
  - id: getFieldSubfields
    intent: List a field's subfields
    question: What subfields are defined on a given field?
  - id: createFieldLocalSubfield
    intent: Add a local subfield to a field
    question: How do I add a new subfield to a field?
  - id: getFieldIndicators
    intent: List a field's indicators
    question: What indicators are defined on a field?
  - id: createFieldLocalIndicator
    intent: Add a local indicator to a field
    question: How do I add a new indicator to a field?
  phrasing_ops: 6
  slug: folio-specification-storage-fields-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides API for managing specification field indicators.
  name: FOLIO Specification Storage Indicators API
  phrasing_intents:
  - id: updateIndicator
    intent: Update a field indicator definition
    question: How do I change the label or order of a field indicator?
  - id: getIndicatorCodes
    intent: List the code definitions of an indicator
    question: What codes are defined for a given field indicator?
  - id: createIndicatorLocalCode
    intent: Add a local code to a field indicator
    question: How do I add a new code to a field indicator?
  - id: deleteIndicatorCode
    intent: Delete an indicator code definition
    question: How do I remove a code from a field indicator?
  - id: updateIndicatorCode
    intent: Update an indicator code definition
    question: How do I rename or deprecate an existing indicator code?
  phrasing_ops: 5
  slug: folio-specification-storage-indicators-api
- baseURL_template: https://{environment}-okapi.ci.folio.org
  baseurl_source: spec_template
  description: Provides API for managing specification field subfields.
  name: FOLIO Specification Storage Subfields API
  phrasing_intents:
  - id: deleteSubfield
    intent: Delete a subfield definition
    question: How do I remove a subfield definition?
  - id: updateSubfield
    intent: Update a subfield definition
    question: How do I change the label or code of an existing subfield?
  phrasing_ops: 2
  slug: folio-specification-storage-subfields-api
- baseURL: /tlr/staff-slips
  baseurl_source: spec
  description: The staffSlips API from FOLIO — 2 operation(s) for staffslips.
  name: FOLIO Staff Slips API
  phrasing_intents:
  - id: getPickSlips
    intent: Get pick slips for a service point
    question: What items are waiting for pickup at a service point?
  - id: getSearchSlips
    intent: Get search slips for a service point
    question: What items are waiting for a search at a service point?
  phrasing_ops: 2
  slug: folio-staffslips-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Statistics API from FOLIO — 2 operation(s) for statistics.
  name: FOLIO Statistics API
  phrasing_intents:
  - id: getKbCountStatistics
    intent: Count knowledge base records across all packages
    question: How many knowledge base records exist across all packages in my tenant?
  - id: getSasCountStatistics
    intent: Count agreements and entitlements
    question: How many agreements and entitlements exist across all packages in my tenant?
  phrasing_ops: 2
  slug: folio-statistics-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The String Templates API from FOLIO — 4 operation(s) for string templates.
  name: FOLIO String Templates API
  phrasing_intents:
  - id: getStringTemplates
    intent: List string templates for URL templating
    question: Which string templates exist for customising or proxying platform URLs?
  - id: postStringTemplate
    intent: Create a string template
    question: How do I create a template that customises a platform's URL with Handlebars?
  - id: getStringTemplate
    intent: Get a string template
    question: What rule does a specific string template use?
  - id: putStringTemplate
    intent: Update a string template
    question: How do I change the rule of an existing string template?
  - id: deleteStringTemplate
    intent: Delete a string template
    question: How do I remove a string template I no longer use?
  - id: refreshTemplatedUrls
    intent: Trigger a refresh of templated URLs
    question: How do I re-run string templates for every Platform?
  - id: getStringTemplatesForPlatform
    intent: List string templates for a platform
    question: Which string templates apply to a given platform?
  phrasing_ops: 7
  slug: folio-string-templates-api
- baseURL: https://stub.com/
  baseurl_source: spec
  description: The Stub API from FOLIO — 1 operation(s) for stub.
  name: FOLIO Stub API
  phrasing_intents:
  - id: getStub
    intent: Get the stub response
    question: What does the stub endpoint return?
  phrasing_ops: 1
  slug: folio-stub-api
- baseURL: /inventory
  baseurl_source: spec
  description: The subjectSources API from FOLIO — 1 operation(s) for subjectsources.
  name: FOLIO Subject Sources API
  phrasing_intents:
  - id: getSubjectSources
    intent: List subject sources in inventory
    question: Which subject sources are available in the inventory?
  phrasing_ops: 1
  slug: folio-subjectsources-api
- baseURL: /inventory
  baseurl_source: spec
  description: The subjectTypes API from FOLIO — 1 operation(s) for subjecttypes.
  name: FOLIO Subject Types API
  phrasing_intents:
  - id: getSubjectTypes
    intent: List inventory subject types
    question: What kinds of inventory subject types exist?
  phrasing_ops: 1
  slug: folio-subjecttypes-api
- description: The Tags API from FOLIO — 2 operation(s) for tags.
  name: FOLIO Tags API
  phrasing_intents:
  - id: getTagCollection
    intent: List tags
    question: What tags are defined in Folio?
  - id: postTag
    intent: Create a tag
    question: How do I create a new tag?
  - id: getTagById
    intent: Get a tag
    question: What label and description does a tag have?
  - id: putTagById
    intent: Rename or update a tag
    question: How do I rename a tag?
  - id: deleteTagById
    intent: Delete a tag
    question: How do I delete a tag?
  phrasing_ops: 5
  slug: folio-tags-api
- baseURL: /mosaic
  baseurl_source: spec
  description: The Template API from FOLIO — 1 operation(s) for template.
  name: FOLIO Template API
  phrasing_intents:
  - id: generateDefaultTemplate
    intent: Generate a default configuration template
    question: How do I get a default configuration template for a new integration?
  phrasing_ops: 1
  slug: folio-template-api
- description: The Tenant Addresses API from FOLIO — 2 operation(s) for tenant addresses.
  name: FOLIO Tenant Addresses API
  phrasing_intents:
  - id: getTenantAddresses
    intent: List tenant addresses
    question: Which addresses are configured for my tenant?
  - id: createTenantAddress
    intent: Create a tenant address
    question: How do I add a new address for a tenant?
  - id: getTenantAddress
    intent: Get a tenant address
    question: What is the address text for one tenant address?
  - id: updateTenantAddress
    intent: Update a tenant address
    question: How do I change the address text of an existing tenant address?
  - id: deleteTenantAddress
    intent: Delete a tenant address
    question: How do I remove an address from a tenant?
  phrasing_ops: 5
  slug: folio-tenant-addresses-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: the tenant API
  name: FOLIO Tenant API
  phrasing_intents:
  - id: postTenant
    intent: Create, upgrade or delete a tenant
    question: How do I create a new tenant?
  - id: getTenant
    intent: Check whether a tenant exists
    question: Has a tenant with a given operation ID already been created?
  - id: deleteTenant
    intent: Drop a tenant
    question: How do I drop a tenant I no longer need?
  phrasing_ops: 3
  slug: folio-tenant-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The tenant-attributes API from FOLIO — 2 operation(s) for tenant-attributes.
  name: FOLIO Tenant Attributes API
  phrasing_intents:
  - id: getTenantAttributes
    intent: List a tenant's attributes
    question: What attributes are set on a Folio tenant?
  - id: createTenantAttributes
    intent: Set a tenant's attributes
    question: How do I replace all attributes on a tenant at once?
  - id: getTenantAttribute
    intent: Get one tenant attribute
    question: What value does a single attribute on a tenant have?
  - id: updateTenantAttribute
    intent: Update a tenant attribute
    question: How do I change the value of one attribute on a tenant?
  - id: deleteTenantAttribute
    intent: Delete a tenant attribute
    question: How do I remove an attribute from a tenant?
  phrasing_ops: 5
  slug: folio-tenant-attributes-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The tenant-controller API from FOLIO — 1 operation(s) for tenant-controller.
  name: FOLIO Tenant Controller API
  phrasing_intents:
  - id: create
    intent: Create a tenant
    question: How do I create a new tenant in Folio?
  - id: delete
    intent: Delete a tenant
    question: How do I delete a tenant?
  phrasing_ops: 2
  slug: folio-tenant-controller-api
- description: The tenant-settings API from FOLIO — 3 operation(s) for tenant-settings.
  name: FOLIO Tenant Settings API
  phrasing_intents:
  - id: getConfigGroups
    intent: List configuration groups
    question: What configuration groups exist in my Folio authority?
  - id: getGroupSettings
    intent: Get settings of a config group
    question: What settings does a particular configuration group have?
  - id: updateGroupSetting
    intent: Update a setting in a config group
    question: How do I change a single setting in a configuration group?
  phrasing_ops: 3
  slug: folio-tenant-settings-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The tenants API from FOLIO — 7 operation(s) for tenants.
  name: FOLIO Tenants API
  phrasing_intents:
  - id: createTenant
    intent: Create a new tenant
    question: How do I add a new tenant to a consortium?
  - id: getTenantsByQuery
    intent: Search tenants by query
    question: How do I find a tenant by name or type with a CQL query?
  - id: getTenantById
    intent: Get a tenant by id
    question: What details are stored for one tenant?
  - id: updateTenantById
    intent: Update a tenant's details
    question: How do I rename an existing tenant?
  - id: deleteTenantById
    intent: Delete a tenant by id
    question: How do I remove a tenant from a consortium by its id?
  - id: updateTenant
    intent: Rename a tenant in a consortium
    question: How do I rename a tenant that belongs to a consortium?
  - id: deleteTenantsByTenantId
    intent: Delete a tenant from a consortium
    question: How do I remove a tenant from a consortium?
  - id: getTenantDetailsById
    intent: Get a tenant's details in a consortium
    question: How do I see a tenant's details within a specific consortium?
  phrasing_ops: 14
  slug: folio-tenants-api
- baseURL: /
  baseurl_source: spec
  description: The TestDocumentDelivery API from FOLIO — 2 operation(s) for testdocumentdelivery.
  name: FOLIO Test Document Delivery API
  phrasing_intents:
  - id: offer
    intent: Offer a test document delivery
    question: Can I create a test document delivery offer for a patron?
  - id: register
    intent: Register a test document delivery system
    question: How do I register a test document delivery system for a library?
  phrasing_ops: 2
  slug: folio-testdocumentdelivery-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Title instances API from FOLIO — 2 operation(s) for title instances.
  name: FOLIO Title instances API
  phrasing_intents:
  - id: getTitleInstances
    intent: Search open access title instances
    question: How do I find open access journals that are not yet linked to a subscription?
  - id: getTitleInstance
    intent: Get an open access title instance
    question: How do I look up one OA title instance by its ID?
  phrasing_ops: 2
  slug: folio-title-instances-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Titles API from FOLIO — 4 operation(s) for titles.
  name: FOLIO Titles API
  phrasing_intents:
  - id: getTitles
    intent: List all title instances
    question: What title instances are in my library's ERM?
  - id: getTitle
    intent: Get one title instance
    question: What coverage and identifiers does a specific title instance have?
  - id: putTitle
    intent: Update a title instance
    question: How do I change the coverage dates on a title instance?
  - id: getEntitledTitles
    intent: List entitled title instances
    question: Which title instances am I entitled to access?
  - id: getElectronicTitles
    intent: List electronic title instances
    question: Which electronic journals are in my library's ERM?
  phrasing_ops: 5
  slug: folio-titles-api
- description: The tlrSettings API from FOLIO — 1 operation(s) for tlrsettings.
  name: FOLIO Tlr Settings API
  phrasing_intents:
  - id: getTlrSettings
    intent: Get TLR settings
    question: Are TLR features enabled in my Folio environment?
  - id: putTlrSettings
    intent: Update TLR settings
    question: How do I turn on the TLR feature for my tenants?
  phrasing_ops: 2
  slug: folio-tlrsettings-api
- description: The transactions API from FOLIO — 6 operation(s) for transactions.
  name: FOLIO Transactions API
  phrasing_intents:
  - id: createCirculationRequest
    intent: Request an item for a patron
    question: How do I place a circulation request for a patron?
  - id: updateTransactionDetails
    intent: Update a transaction's details
    question: How do I change the details of a transaction in DCB?
  - id: getTransactionStatusById
    intent: Get a transaction's status
    question: What is the current status of a transaction?
  - id: updateTransactionStatus
    intent: Update a transaction's status
    question: How do I change a transaction's status?
  - id: getTransactionStatusList
    intent: List transaction statuses between two dates
    question: Which transactions changed status between two dates?
  - id: renewItemLoanByTransactionId
    intent: Renew a loan transaction
    question: How do I renew a loan transaction?
  - id: blockItemRenewalByTransactionId
    intent: Block further renewals on a transaction
    question: How do I stop a patron from renewing a transaction?
  - id: unblockItemRenewalByTransactionId
    intent: Allow renewals again on a transaction
    question: How do I allow a patron to renew a transaction again?
  phrasing_ops: 8
  slug: folio-transactions-api
- baseURL: /data-export/
  baseurl_source: spec
  description: The Transformation Fields API from FOLIO — 1 operation(s) for transformation fields.
  name: FOLIO Transformation Fields API
  phrasing_intents:
  - id: getTransformationFields
    intent: List transformation fields
    question: What transformation fields are available for data exports?
  phrasing_ops: 1
  slug: folio-transformation-fields-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The trigger-entity-controller API from FOLIO — 2 operation(s) for trigger-entity-controller.
  name: FOLIO Trigger Entity Controller API
  phrasing_intents:
  - id: getCollectionResource-trigger-get
    intent: List entity triggers
    question: Which entity triggers are configured in my Folio account?
  - id: postCollectionResource-trigger-post
    intent: Create an entity trigger
    question: How do I create a trigger that fires when an entity changes?
  - id: getItemResource-trigger-get
    intent: Get an entity trigger
    question: How do I look up one entity trigger by ID?
  - id: putItemResource-trigger-put
    intent: Replace an entity trigger
    question: How do I overwrite an entity trigger's path pattern and method?
  - id: deleteItemResource-trigger-delete
    intent: Delete an entity trigger
    question: How do I remove an entity trigger I no longer need?
  - id: patchItemResource-trigger-patch
    intent: Update an entity trigger
    question: How do I change just the path pattern of an existing entity trigger?
  phrasing_ops: 6
  slug: folio-trigger-entity-controller-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The trigger-search-controller API from FOLIO — 1 operation(s) for trigger-search-controller.
  name: FOLIO Trigger Search Controller API
  phrasing_intents:
  - id: executeSearch-trigger-get
    intent: Search triggers
    question: How do I find all triggers of a given type?
  phrasing_ops: 1
  slug: folio-trigger-search-controller-api
- baseURL: /asrService/asr/
  baseurl_source: spec
  description: The UpdateASRItemStatusAvailable API from FOLIO — 1 operation(s) for updateasritemstatusavailable.
  name: FOLIO Update ASR Item Status Available API
  phrasing_intents:
  - id: updateAsrItemReturn
    intent: Mark an ASR item as returned
    question: How do I record that an item has been returned to the library?
  phrasing_ops: 1
  slug: folio-updateasritemstatusavailable-api
- baseURL: /asrService/asr/
  baseurl_source: spec
  description: The UpdateASRItemStatusBeingRetrieved API from FOLIO — 1 operation(s) for updateasritemstatusbeingretrieved.
  name: FOLIO Update ASR Item Status Being Retrieved API
  phrasing_intents:
  - id: updateAsrItemCheckIn
    intent: Check in an item from the ASR storage
    question: How do I check in an item from the automated storage and retrieval system?
  phrasing_ops: 1
  slug: folio-updateasritemstatusbeingretrieved-api
- description: The upload API from FOLIO — 1 operation(s) for upload.
  name: FOLIO Upload API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file for linked data import
    question: How do I upload a local file so it can be imported as linked data?
  phrasing_ops: 1
  slug: folio-upload-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The user-capability API from FOLIO — 2 operation(s) for user-capability.
  name: FOLIO User Capability API
  phrasing_intents:
  - id: createUserCapabilities
    intent: Assign capabilities to a user
    question: How do I give a user a new capability?
  - id: getUserCapabilities
    intent: Search user capabilities
    question: Which capabilities are assigned to a given user?
  - id: findCapabilitiesByUserId
    intent: List a user's capabilities
    question: What capabilities does a particular user have?
  - id: updateUserCapabilities
    intent: Replace a user's capabilities
    question: How do I replace the capabilities a user already has?
  - id: deleteUserCapabilities
    intent: Remove all capabilities from a user
    question: How do I revoke every capability from a user?
  phrasing_ops: 5
  slug: folio-user-capability-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The user-capability-set API from FOLIO — 3 operation(s) for user-capability-set.
  name: FOLIO User Capability Set API
  phrasing_intents:
  - id: createUserCapabilitySets
    intent: Assign capability sets to a user
    question: How do I give a user a new set of capabilities?
  - id: getUserCapabilitySets
    intent: Find users by capability set query
    question: Which users have a given capability set assigned to them?
  - id: queryUserCapabilitySets
    intent: Get effective capability sets for users
    question: What capability sets does each of these users have, including inherited ones?
  - id: getCapabilitySetsByUserId
    intent: List a user's capability sets
    question: Which capability sets are assigned to a particular user?
  - id: updateUserCapabilitySets
    intent: Replace a user's capability sets
    question: How do I replace a user's capability sets entirely?
  - id: deleteUserCapabilitySets
    intent: Remove all capability sets from a user
    question: How do I revoke every capability set from a user?
  phrasing_ops: 6
  slug: folio-user-capability-set-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The user-custom-field-mappings API from FOLIO — 1 operation(s) for user-custom-field-mappings.
  name: FOLIO User Custom Field Mappings API
  phrasing_intents:
  - id: getUserCustomFieldMapping
    intent: Get a user custom field mapping
    question: What does a user custom field mapping map?
  - id: updateUserCustomFieldMapping
    intent: Update a user custom field mapping
    question: How do I change which local agency codes map to a user custom field?
  - id: createUserCustomFieldMapping
    intent: Map custom fields to local agency codes
    question: How do I map a patron custom field to local agency codes on a central server?
  phrasing_ops: 3
  slug: folio-user-custom-field-mappings-api
- baseURL_template: /consortia/{consortiumId}/
  baseurl_source: spec_template
  description: The User Tenants API from FOLIO — 2 operation(s) for user tenants.
  name: FOLIO User Tenants API
  phrasing_intents:
  - id: getUserTenants
    intent: List user-tenant associations
    question: Which tenants is a particular user associated with in a consortium?
  - id: postUserTenants
    intent: Associate a user with a tenant
    question: How do I give a user access to a tenant in a consortium?
  - id: deleteUserTenant
    intent: Remove a user-tenant association
    question: How do I revoke a user's access to a tenant?
  - id: getUserTenantByAssociationId
    intent: Get a user-tenant association
    question: How do I look up one user-tenant association by its ID?
  phrasing_ops: 4
  slug: folio-user-tenants-api
- baseURL: /users/
  baseurl_source: spec
  description: The Users API from FOLIO — 8 operation(s) for users.
  name: FOLIO Users API
  phrasing_intents:
  - id: createUser
    intent: Create a library patron or staff user
    question: How do I add a new library patron with a barcode?
  - id: getUsers
    intent: List users in the library system
    question: How do I list all users in the library system?
  - id: userExists
    intent: Check whether a user exists
    question: How do I check if a patron already has a library account?
  - id: setPin
    intent: Set a patron's PIN
    question: How do I set a PIN for a library patron?
  - id: verifyPin
    intent: Verify a patron's PIN
    question: How do I check whether a patron's PIN is correct?
  - id: postUsersKeycloakUsers
    intent: Create a Keycloak user
    question: How do I create a user in the Keycloak identity provider?
  - id: updateUser
    intent: Update a Keycloak user
    question: How do I change a patron's barcode or enrollment date?
  - id: getUser
    intent: Get a Keycloak user
    question: How do I look up a user in the Keycloak identity provider?
  phrasing_ops: 11
  slug: folio-users-api
- baseURL: /ebsconet/
  baseurl_source: spec
  description: The Validate API from FOLIO — 1 operation(s) for validate.
  name: FOLIO Validate API
  phrasing_intents:
  - id: getValidation
    intent: Validate a record
    question: How do I check whether a record is valid?
  phrasing_ops: 1
  slug: folio-validate-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Validation API from FOLIO — 4 operation(s) for validation.
  name: FOLIO Validation API
  phrasing_intents:
  - id: postValidateSubscriptionAgreement
    intent: Validate a subscription agreement record
    question: Can I check a whole subscription agreement record against its domain rules?
  - id: postValidateSubscriptionAgreementProperty
    intent: Validate one property on a subscription agreement
    question: Is a single subscription agreement property valid by itself?
  - id: postValidateRemoteKB
    intent: Validate a remote knowledge base record
    question: Can I validate a full remote knowledge base record?
  - id: postValidateRemoteKBProperty
    intent: Validate one property on a remote knowledge base
    question: Is a single remote KB property valid on its own?
  phrasing_ops: 4
  slug: folio-validation-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The verify-patron-d2ir API from FOLIO — 1 operation(s) for verify-patron-d2ir.
  name: FOLIO Verify Patron D2ir API
  phrasing_intents:
  - id: verifyPatron
    intent: Verify a patron for D2IR circulation
    question: How does the central server verify a patron's library card?
  phrasing_ops: 1
  slug: folio-verify-patron-d2ir-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: The version API from FOLIO — 1 operation(s) for version.
  name: FOLIO Version API
  phrasing_intents:
  - id: getVersion
    intent: Get the Okapi version
    question: Which version of Okapi is the server running?
  phrasing_ops: 1
  slug: folio-version-api
- baseURL: /inn-reach/
  baseurl_source: spec
  description: The visible-patron-field-configuration API from FOLIO — 1 operation(s) for visible-patron-field-configuration.
  name: FOLIO Visible Patron Field Configuration API
  phrasing_intents:
  - id: getConfigurationByCentralServerId
    intent: Get a central server's visible patron fields
    question: Which patron fields are visible to staff on a central server?
  - id: updateConfiguration
    intent: Update a central server's visible patron fields
    question: How do I change which patron fields are visible on a central server?
  - id: createConfiguration
    intent: Make patron fields visible
    question: How do I show patron fields on the central server's patron search?
  phrasing_ops: 3
  slug: folio-visible-patron-field-configuration-api
- description: The vocabulary API from FOLIO — 1 operation(s) for vocabulary.
  name: FOLIO Vocabulary API
  phrasing_intents:
  - id: getVocabularyByName
    intent: Get a vocabulary definition
    question: Where can I see the JSON definition of a vocabulary?
  phrasing_ops: 1
  slug: folio-vocabulary-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The workflow-entity-controller API from FOLIO — 2 operation(s) for workflow-entity-controller.
  name: FOLIO Workflow Entity Controller API
  phrasing_intents:
  - id: getCollectionResource-workflow-get
    intent: List workflows
    question: Which workflows are available in my tenant?
  - id: postCollectionResource-workflow-post
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: getItemResource-workflow-get
    intent: Get a workflow
    question: What nodes and setup does a workflow have?
  - id: putItemResource-workflow-put
    intent: Replace a workflow
    question: How do I overwrite a workflow's nodes?
  - id: patchItemResource-workflow-patch
    intent: Update a workflow
    question: Can I deactivate a workflow without replacing it?
  phrasing_ops: 5
  slug: folio-workflow-entity-controller-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The workflow-property-reference-controller API from FOLIO — 2 operation(s) for workflow-property-reference-controller.
  name: FOLIO Workflow Property Reference Controller API
  phrasing_intents:
  - id: followPropertyReference-workflow-get
    intent: List nodes of a workflow
    question: What nodes are in a workflow?
  - id: createPropertyReference-workflow-put
    intent: Replace a workflow's nodes
    question: How do I replace all nodes of a workflow?
  - id: createPropertyReference-workflow-patch
    intent: Patch a workflow's nodes
    question: Can I add or change nodes in a workflow without replacing them?
  - id: followPropertyReference-workflow-get_1
    intent: Get one node of a workflow
    question: What does a single node in a workflow contain?
  phrasing_ops: 4
  slug: folio-workflow-property-reference-controller-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The workflow-search-controller API from FOLIO — 2 operation(s) for workflow-search-controller.
  name: FOLIO Workflow Search Controller API
  phrasing_intents:
  - id: executeSearch-workflow-get
    intent: Check whether a workflow exists
    question: Does a workflow with a given id and version tag exist?
  - id: executeSearch-workflow-get_1
    intent: Get a workflow by id and type
    question: How do I fetch a workflow by its id and type?
  phrasing_ops: 2
  slug: folio-workflow-search-controller-api
- baseURL: https://folio-snapshot-okapi.dev.folio.org
  baseurl_source: spec
  description: The Works API from FOLIO — 3 operation(s) for works.
  name: FOLIO Works API
  phrasing_intents:
  - id: getWorks
    intent: List open access works
    question: Which open access works are indexed in DOAJ?
  - id: getWork
    intent: Get an open access work
    question: What title and status does a specific open access work have?
  - id: putWork
    intent: Update an open access work
    question: How do I change the title of an open access work?
  - id: postWorkCitation
    intent: Import a work from citation metadata
    question: Can I import an open access work and its instances from citation metadata?
  phrasing_ops: 4
  slug: folio-works-api
- baseURL: http://localhost:9000
  baseurl_source: spec
  description: The work flow controller API from FOLIO — 9 operation(s) for work flow controller.
  name: FOLIO work flow controller API
  phrasing_intents:
  - id: deactivateWorkflow
    intent: Deactivate a workflow by name and tag
    question: How do I deactivate a workflow by its name and version tag?
  - id: activateWorkflow
    intent: Activate a workflow
    question: How do I activate a workflow I imported?
  - id: putWorkflowsByIdDeactivate
    intent: Deactivate a workflow by ID (PUT)
    question: Can I deactivate a workflow by its ID with a tenant token?
  - id: putWorkflowsByIdActivate
    intent: Activate a workflow by ID (PUT)
    question: Can I activate a workflow by its ID with a tenant token?
  - id: startWorkflow
    intent: Start a workflow
    question: How do I kick off a workflow by its ID?
  - id: importWorkflow
    intent: Import a workflow from a file
    question: How do I import a workflow definition from a file?
  - id: workflowHistory
    intent: Get the history of a workflow
    question: What has happened in a workflow's execution history?
  - id: searchWorkflows
    intent: Search workflows
    question: Which workflows match a search query?
  phrasing_ops: 9
  slug: folio-work-flow-controller-api
artifact_total: 544
common:
- group: other
  href: https://artifacts.apis.io/folio/capabilities/folio-capability-edges.yml
  title: FOLIO Business Capability Map
  type: CapabilityMap
  url: capabilities/folio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/folio/agentic-access/folio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/folio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/folio/rules/folio-rules.yml
  title: ''
  type: Spectral
  url: rules/folio-rules.yml
- group: design
  href: https://artifacts.apis.io/folio/rules/folio-mod-record-specifications-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/folio-mod-record-specifications-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/folio/json-ld/folio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/folio-context.jsonld
- group: design
  href: https://artifacts.apis.io/folio/vocabulary/folio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/folio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/folio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/folio/data-model/folio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/folio-data-model.yml
- group: design
  href: https://artifacts.apis.io/folio/components/folio-components.yml
  title: ''
  type: Components
  url: components/folio-components.yml
- group: build
  href: https://artifacts.apis.io/folio/cli/folio-cli.yml
  title: ''
  type: CLI
  url: cli/folio-cli.yml
- group: operate
  href: https://artifacts.apis.io/folio/changelog/folio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/folio-changelog.yml
- group: design
  href: https://artifacts.apis.io/folio/conventions/folio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/folio-conventions.yml
- group: design
  href: https://artifacts.apis.io/folio/conventions/folio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/folio-conventions.yml
- group: start
  href: https://artifacts.apis.io/folio/sandbox/folio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/folio-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/folio/lifecycle/folio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/folio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/folio/lifecycle/folio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/folio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/folio/errors/folio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/folio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/folio/conformance/folio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/folio-conformance.yml
- group: other
  href: https://artifacts.apis.io/folio/overlays/folio-edge-caiasoft-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/folio-edge-caiasoft-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/folio/well-known/folio-issues-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/folio-issues-security.txt
- group: auth
  href: https://artifacts.apis.io/folio/well-known/folio-folio-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/folio-folio-org-security.txt
- group: agent
  href: https://artifacts.apis.io/folio/well-known/folio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/folio-well-known.yml
- group: other
  href: https://artifacts.apis.io/folio/hosts/folio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/folio-hosts.yml
- group: other
  href: https://artifacts.apis.io/folio/vendors/folio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/folio-vendors.yml
- group: build
  href: https://artifacts.apis.io/folio/packages/folio-packages.yml
  title: ''
  type: SDKs
  url: packages/folio-packages.yml
- group: build
  href: https://artifacts.apis.io/folio/packages/folio-packages.yml
  title: ''
  type: Packages
  url: packages/folio-packages.yml
- group: auth
  href: https://artifacts.apis.io/folio/authentication/folio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/folio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/folio/security/folio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/folio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.folio.org
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/folio-org/mod-record-specifications/blob/0d5ec1fe5628eb7355fa3feefa30d89e929d543e/.spectral.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.folio.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.folio.org/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.folio.org/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.folio.org/start/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/folio-org
- group: company
  title: ''
  type: Newsroom
  url: https://folio.org/about/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://folio.org/privacy-policy
- group: operate
  title: ''
  type: Roadmap
  url: https://folio.org/platform/roadmap/
- group: operate
  title: ''
  type: Community
  url: https://folio.org/community/
- group: other
  title: ''
  type: Wiki
  url: https://folio-org.atlassian.net/wiki/spaces/COMMUNITY/overview
- group: operate
  title: ''
  type: Slack
  url: https://slack-invitation.folio.org/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/folio_lsp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC4Vs5mb1qgOXPZgso1LESUw
- group: other
  href: https://artifacts.apis.io/folio/privacy/folio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/folio-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/folio-org/folio-eureka-ai-dev
created: '2026-10-09'
description: FOLIO (Future of Libraries is Open) is an open source library services platform (LSP) built by a community of libraries, developers and vendors. Developer documentation and an API reference are published on the FOLIO developer portal (dev.folio.org), user documentation at docs.folio.org, and source code in the folio-org GitHub organization.
finops:
- has_sources: true
  method: derived
  name: FOLIO Finops
  primary_unit: ''
  service_category: ''
  slug: folio-finops
  template: true
image: https://folio.org/wp-content/uploads/2023/08/folio-site-general-Illustration-social-image-1200.jpg
json_schemas:
- name: accessTokenResponse
  property_count: 3
  slug: folio-access-token-response
- name: accessionItem
  property_count: 23
  slug: folio-accession-item
- name: accessionQueue
  property_count: 24
  slug: folio-accession-queue
- name: accessionQueues
  property_count: 2
  slug: folio-accession-queues
- name: accessionRequest
  property_count: 2
  slug: folio-accession-request
- name: agencyLocationMappingDTO
  property_count: 5
  slug: folio-agency-location-mapping-dto
- name: Agreement
  property_count: 28
  slug: folio-agreement
- name: applicationCleanupResult
  property_count: 7
  slug: folio-application-cleanup-result
- name: Application Descriptor Schema
  property_count: 11
  slug: folio-application-descriptor
- name: applicationDescriptors
  property_count: 2
  slug: folio-application-descriptors
- name: applicationDescriptorsValidation
  property_count: 2
  slug: folio-application-descriptors-validation
- name: applicationDiscoveries
  property_count: 2
  slug: folio-application-discoveries
- name: Application Entitlement Flow Schema
  property_count: 9
  slug: folio-application-flow
- name: asrItems
  property_count: 1
  slug: folio-asr-items
- name: asrRequests
  property_count: 1
  slug: folio-asr-requests
- name: assignmentCheckDto
  property_count: 2
  slug: folio-assignment-check-dto
- name: assignmentCheckResponseDto
  property_count: 2
  slug: folio-assignment-check-response-dto
- name: authorityBrowseResult
  property_count: 4
  slug: folio-authority-browse-result
- name: authorityDto
  property_count: 81
  slug: folio-authority-dto
- name: authorityHeadingTypeDtoCollection
  property_count: 2
  slug: folio-authority-heading-type-dto-collection
- name: authorityIdentifierTypeDtoCollection
  property_count: 2
  slug: folio-authority-identifier-type-dto-collection
- name: authorityNoteTypeDto
  property_count: 4
  slug: folio-authority-note-type-dto
- name: authoritySourceFileDtoCollection
  property_count: 2
  slug: folio-authority-source-file-dto-collection
- name: authoritySourceFileDto
  property_count: 10
  slug: folio-authority-source-file-dto
- name: authorityStatsDtoCollection
  property_count: 2
  slug: folio-authority-stats-dto-collection
- name: baseCircRequestDTO
  property_count: 5
  slug: folio-base-circ-request-dto
- name: baseUrl
  property_count: 1
  slug: folio-base-url
- name: BatchHoldingsResponse
  property_count: 2
  slug: folio-batch-holdings-response
- name: batchJobStatusDto
  property_count: 9
  slug: folio-batch-job-status-dto
- name: bffRequest
  property_count: 22
  slug: folio-bff-request
- name: bibInfoResponseDTO
  property_count: 4
  slug: folio-bib-info-response-dto
- name: browseConfigCollection
  property_count: 2
  slug: folio-browse-config-collection
- name: browseConfig
  property_count: 3
  slug: folio-browse-config
- name: BulkOperationDto
  property_count: 40
  slug: folio-bulk-operation-dto
- name: calendarCollection
  property_count: 2
  slug: folio-calendar-collection
- name: calendar
  property_count: 8
  slug: folio-calendar
- name: callNumberBrowseResult
  property_count: 4
  slug: folio-call-number-browse-result
- name: Capabilities Object Schema
  property_count: 2
  slug: folio-capabilities
- name: Capability Set Object Schema
  property_count: 14
  slug: folio-capability
- name: Capability Set Object Schema
  property_count: 12
  slug: folio-capability-set
- name: Capability Sets Object Schema
  property_count: 2
  slug: folio-capability-sets
- name: centralPatronTypeMappingsDTO
  property_count: 2
  slug: folio-central-patron-type-mappings-dto
- name: centralServerAgenciesDTO
  property_count: 2
  slug: folio-central-server-agencies-dto
- name: centralServerDTO
  property_count: 14
  slug: folio-central-server-dto
- name: centralServerItemTypesDTO
  property_count: 2
  slug: folio-central-server-item-types-dto
- name: centralServerPatronTypesDTO
  property_count: 2
  slug: folio-central-server-patron-types-dto
- name: centralServersDTO
  property_count: 2
  slug: folio-central-servers-dto
- name: channel
  property_count: 13
  slug: folio-channel
- name: ChargeResultsArray
  property_count: 0
  slug: folio-charge-results-array
- name: ChargeResults
  property_count: 7
  slug: folio-charge-results
- name: Charge
  property_count: 19
  slug: folio-charge
- name: checkInResponse
  property_count: 3
  slug: folio-check-in-response
- name: checkOutResponse
  property_count: 19
  slug: folio-check-out-response
- name: ChecklistItemDefinitionResultsArray
  property_count: 0
  slug: folio-checklist-item-definition-results-array
- name: ChecklistItemDefinitionResults
  property_count: 7
  slug: folio-checklist-item-definition-results
- name: ChecklistItemDefinition
  property_count: 7
  slug: folio-checklist-item-definition
- name: circulationItem
  property_count: 10
  slug: folio-circulation-item
- name: circulationItems
  property_count: 2
  slug: folio-circulation-items
- name: Loan
  property_count: 33
  slug: folio-circulation-loan
- name: claimItemReturnedRequest
  property_count: 2
  slug: folio-claim-item-returned-request
- name: classificationNumberBrowseResult
  property_count: 4
  slug: folio-classification-number-browse-result
- name: config
  property_count: 2
  slug: folio-config
- name: ContentsRequest
  property_count: 5
  slug: folio-contents-request
- name: contributionCriteriaDTO
  property_count: 6
  slug: folio-contribution-criteria-dto
- name: contributionDTO
  property_count: 15
  slug: folio-contribution-dto
- name: contributionsDTO
  property_count: 2
  slug: folio-contributions-dto
- name: contributorBrowseResult
  property_count: 4
  slug: folio-contributor-browse-result
- name: CorrespondenceResultsArray
  property_count: 0
  slug: folio-correspondence-results-array
- name: CorrespondenceResults
  property_count: 7
  slug: folio-correspondence-results
- name: Correspondence
  property_count: 9
  slug: folio-correspondence
- name: Credential Existence Schema
  property_count: 1
  slug: folio-credentials-existence
- name: Custom Entity Type Schema
  property_count: 21
  slug: folio-custom-entity-type
- name: CustomPropertyDefinition
  property_count: 10
  slug: folio-custom-property-definition
- name: DashboardWidgetDefinition
  property_count: 4
  slug: folio-dashboard-widget-definition
- name: dataRefreshResponse
  property_count: 2
  slug: folio-data-refresh-response
- name: declareClaimedReturnedItemAsMissingRequest
  property_count: 1
  slug: folio-declare-claimed-returned-item-as-missing-request
- name: declareItemLostRequest
  property_count: 3
  slug: folio-declare-item-lost-request
- name: DeploymentDescriptor
  property_count: 5
  slug: folio-deployment-descriptor
- name: Tenant Desired State Request Schema
  property_count: 2
  slug: folio-desired-state-request-body
- name: ebsconet_order_line
  property_count: 17
  slug: folio-ebsconet-order-line
- name: EntityType
  property_count: 15
  slug: folio-entity-type
- name: EntityTypeSummaries
  property_count: 2
  slug: folio-entity-type-summaries
- name: entries
  property_count: 2
  slug: folio-entries
- name: entry
  property_count: 5
  slug: folio-entry
- name: ErmResource
  property_count: 17
  slug: folio-erm-resource
- name: exportAllRequest
  property_count: 5
  slug: folio-export-all-request
- name: ExportConfigCollection
  property_count: 2
  slug: folio-export-config-collection
- name: ExportConfig
  property_count: 8
  slug: folio-export-config
- name: ExportEntry
  property_count: 14
  slug: folio-export-entry
- name: exportRequest
  property_count: 11
  slug: folio-export-request
- name: Tenant Entitlement Result Schema
  property_count: 3
  slug: folio-extended-entitlements
- name: failedRecord
  property_count: 11
  slug: folio-failed-record
- name: featureConfig
  property_count: 2
  slug: folio-feature-config
- name: featureConfigs
  property_count: 2
  slug: folio-feature-configs
- name: fileDefinition
  property_count: 8
  slug: folio-file-definition
- name: Control Flow Schema
  property_count: 8
  slug: folio-flow
- name: Flow Stage Schema
  property_count: 10
  slug: folio-flow-stage
- name: importJob
  property_count: 11
  slug: folio-import-job
- name: innReachTransactionDTO
  property_count: 7
  slug: folio-inn-reach-transaction-dto
- name: InstanceHoldings
  property_count: 2
  slug: folio-instance-holdings
- name: instructors
  property_count: 2
  slug: folio-instructors
- name: InternalContactResultsArray
  property_count: 0
  slug: folio-internal-contact-results-array
- name: InternalContactResults
  property_count: 7
  slug: folio-internal-contact-results
- name: InternalContact
  property_count: 4
  slug: folio-internal-contact
- name: itemShippedDTO
  property_count: 13
  slug: folio-item-shipped-dto
- name: jobProfile
  property_count: 12
  slug: folio-job-profile
- name: Kb
  property_count: 18
  slug: folio-kb
- name: languageConfig
  property_count: 2
  slug: folio-language-config
- name: languageConfigs
  property_count: 2
  slug: folio-language-configs
- name: License
  property_count: 20
  slug: folio-license
- name: license-terms-batch
  property_count: 1
  slug: folio-license-terms-batch
- name: license-terms
  property_count: 1
  slug: folio-license-terms
- name: Link
  property_count: 8
  slug: folio-link
- name: localHoldDTO
  property_count: 15
  slug: folio-local-hold-dto
- name: Login Credentials Schema
  property_count: 3
  slug: folio-login-credentials
- name: mappingProfile
  property_count: 14
  slug: folio-mapping-profile
- name: mediatedRequest
  property_count: 31
  slug: folio-mediated-request
- name: Mail Entity Schema
  property_count: 5
  slug: folio-message-request
- name: messageResponse
  property_count: 1
  slug: folio-message-response
- name: moduleDiscoveries
  property_count: 2
  slug: folio-module-discoveries
- name: Module Reinstall Request Schema
  property_count: 3
  slug: folio-module-reinstall-request-body
- name: PackageIngestResult
  property_count: 9
  slug: folio-package-ingest-result
- name: pagingSlipsDTO
  property_count: 2
  slug: folio-paging-slips-dto
- name: parsedRecordContentCollection
  property_count: 1
  slug: folio-parsed-record-content-collection
- name: Patron Pin Schema
  property_count: 2
  slug: folio-patron-pin-with-id
- name: PersistentJob
  property_count: 14
  slug: folio-persistent-job
- name: PoliciesResponse
  property_count: 6
  slug: folio-policies-response
- name: profile_dto
  property_count: 11
  slug: folio-profile-dto
- name: IDs of deleted queries
  property_count: 1
  slug: folio-purged-queries
- name: QueryDetails
  property_count: 11
  slug: folio-query-details
- name: queryStatusSummaries
  property_count: 0
  slug: folio-query-status-summaries
- name: quickExportRequest
  property_count: 7
  slug: folio-quick-export-request
- name: refreshToken
  property_count: 1
  slug: folio-refresh-token
- name: reindexJobDtoCollection
  property_count: 2
  slug: folio-reindex-job-dto-collection
- name: reindexJobDto
  property_count: 5
  slug: folio-reindex-job-dto
- name: reportCost
  property_count: 11
  slug: folio-report-cost
- name: reportDataEntries
  property_count: 2
  slug: folio-report-data-entries
- name: report
  property_count: 12
  slug: folio-report
- name: reportStatus
  property_count: 3
  slug: folio-report-status
- name: reportTitles
  property_count: 2
  slug: folio-report-titles
- name: request-ids
  property_count: 1
  slug: folio-request-ids
- name: request
  property_count: 33
  slug: folio-request
- name: ResponseErrors
  property_count: 2
  slug: folio-response-errors
- name: returnItemResponse
  property_count: 1
  slug: folio-return-item-response
- name: rtacRequest
  property_count: 1
  slug: folio-rtac-request
- name: Setting
  property_count: 6
  slug: folio-setting
- name: SettingsCollection
  property_count: 2
  slug: folio-settings-collection
- name: signRefreshToken
  property_count: 2
  slug: folio-sign-refresh-token
- name: signTokenPayload
  property_count: 1
  slug: folio-sign-token-payload
- name: singleDayOpeningCollection
  property_count: 2
  slug: folio-single-day-opening-collection
- name: step
  property_count: 6
  slug: folio-step
- name: storageConfiguration
  property_count: 11
  slug: folio-storage-configuration
- name: storageConfigurations
  property_count: 2
  slug: folio-storage-configurations
- name: subjectBrowseResult
  property_count: 4
  slug: folio-subject-browse-result
- name: SubmitQuery
  property_count: 5
  slug: folio-submit-query
- name: surroundingOpenings
  property_count: 1
  slug: folio-surrounding-openings
- name: Tenant Attribute Schema
  property_count: 4
  slug: folio-tenant-attribute
- name: Tenant job attributes
  property_count: 4
  slug: folio-tenant-attributes
- name: Tenant job
  property_count: 6
  slug: folio-tenant-job
- name: Tenant Schema
  property_count: 7
  slug: folio-tenant
- name: Tenants Schema
  property_count: 2
  slug: folio-tenants
- name: TestDocumentDeliveryOffer
  property_count: 13
  slug: folio-test-document-delivery-offer
- name: TestDocumentDeliveryRegister
  property_count: 4
  slug: folio-test-document-delivery-register
- name: titleDataEntries
  property_count: 2
  slug: folio-title-data-entries
- name: tokenResponseLegacy
  property_count: 1
  slug: folio-token-response-legacy
- name: tokenResponse
  property_count: 3
  slug: folio-token-response
- name: token
  property_count: 1
  slug: folio-token
- name: transactionHoldDTO
  property_count: 27
  slug: folio-transaction-hold-dto
- name: transformation
  property_count: 5
  slug: folio-transformation
- name: transformationStepAssociation
  property_count: 6
  slug: folio-transformation-step-association
- name: updateAsrItem
  property_count: 3
  slug: folio-update-asr-item
- name: Update Credentials Schema
  property_count: 4
  slug: folio-update-credentials
- name: UpdateUsedByRequest
  property_count: 2
  slug: folio-update-used-by-request
- name: user-results
  property_count: 3
  slug: folio-user-results
- name: User Schema
  property_count: 20
  slug: folio-userdata
- name: validation_response
  property_count: 1
  slug: folio-validation-response
- name: Workflow
  property_count: 10
  slug: folio-workflow
jsonld:
- class_count: 120
  name: Folio Context
  property_count: 291
  slug: folio-context
layout: provider
modified: '2026-10-09'
name: FOLIO
nav: Providers
network: true
overview: 'FOLIO publishes 101 API contracts, indexed on the [APIs.io](https://apis.io/) network as 352 APIs, including Access Control API, Accessions API, Action Controller API, and 349 more. Tagged areas include Company, Library, Library Services Platform, Open Source, and Microservices.


  The FOLIO catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  FOLIO''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: FOLIO Plans Pricing
  plan_count: 0
  slug: folio-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: FOLIO Rate Limits
  slug: folio-rate-limits
rules:
- authorship: provider
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: FOLIO — mod record specifications rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 5
  slug: folio-mod-record-specifications-spectral-rules
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: FOLIO API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: folio-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 18.4
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 55.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.88
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.3
    catalog_earned_first_party: 18.0
    catalog_gap: 49.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 76.5
    contract_quality: 60.2
    developer_ergonomics: 78.5
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 7.5
      derived: 0
      marker_coverage: 0.0
      total: 301
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/folio/folio-2026-10-11T104602.png
security:
- kind: authentication
  name: FOLIO Authentication
  slug: folio-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: FOLIO Domain Security
  slug: folio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: check-out-and-check-in-by-barcode
  slug: folio-check-out-and-check-in-by-barcode
  url: https://artifacts.apis.io/folio/skills/folio-check-out-and-check-in-by-barcode.md
- name: mediated-request-review
  slug: folio-mediated-request-review
  url: https://artifacts.apis.io/folio/skills/folio-mediated-request-review.md
- name: patron-lookup-and-pin-verify
  slug: folio-patron-lookup-and-pin-verify
  url: https://artifacts.apis.io/folio/skills/folio-patron-lookup-and-pin-verify.md
- name: place-and-track-a-request
  slug: folio-place-and-track-a-request
  url: https://artifacts.apis.io/folio/skills/folio-place-and-track-a-request.md
- name: search-catalog-and-check-availability
  slug: folio-search-catalog-and-check-availability
  url: https://artifacts.apis.io/folio/skills/folio-search-catalog-and-check-availability.md
- name: service-point-opening-hours
  slug: folio-service-point-opening-hours
  url: https://artifacts.apis.io/folio/skills/folio-service-point-opening-hours.md
slug: folio
tags:
- Company
- Library
- Library Services Platform
- Open Source
- Microservices
- Education
website: https://www.folio.org
---
