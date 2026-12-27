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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 3
  name: IVANS Agentic Access
  operation_count: 248
  slug: ivans-agentic-access
  summary_line: 248 operations · 110 acting · 3 human-in-the-loop
api_count: 9
apis:
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The agents API from IVANS — 2 operation(s) for agents.
  name: IVANS Agents API
  phrasing_intents:
  - id: agents_create
    intent: Register a new agent
    question: How do I register a new agent with an NPN?
  - id: agents_list
    intent: List agents
    question: Which agents are registered under my agency?
  - id: agents_retrieve
    intent: Get an agent
    question: What are the details of a specific agent?
  - id: agents_update
    intent: Update an agent
    question: How do I deactivate an agent?
  phrasing_ops: 4
  slug: ivans-agents-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The all-markets API from IVANS — 2 operation(s) for all-markets.
  name: IVANS All Markets API
  phrasing_intents:
  - id: all_markets_list
    intent: List all IVANS markets
    question: Which markets exist across the IVANS Distribution Platform?
  - id: all_markets_retrieve
    intent: Get an IVANS market
    question: How do I look up one IVANS market by UUID?
  phrasing_ops: 2
  slug: ivans-all-markets-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The AmsProducts API from IVANS — 1 operation(s) for amsproducts.
  name: IVANS Ams Products API
  phrasing_intents:
  - id: getApiAmsprovidersByProviderIdAmsProducts
    intent: List management system products
    question: Which products does a management system provider offer?
  phrasing_ops: 1
  slug: ivans-amsproducts-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The AmsProviders API from IVANS — 1 operation(s) for amsproviders.
  name: IVANS Ams Providers API
  phrasing_intents:
  - id: getApiAmsProviders
    intent: List AMS providers for the Download product
    question: Which management system providers are available for the IVANS Download product?
  phrasing_ops: 1
  slug: ivans-amsproviders-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The AmsVersions API from IVANS — 2 operation(s) for amsversions.
  name: IVANS Ams Versions API
  phrasing_intents:
  - id: getApiAmsproductsByAmsProductIdAmsVersions
    intent: List AMS versions for a product
    question: Which AMS versions are available for a management system product?
  - id: getApiAmsVersionsByVersionId
    intent: Get an AMS version
    question: What details are stored for one AMS version?
  phrasing_ops: 2
  slug: ivans-amsversions-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Auto Service API from IVANS — 4 operation(s) for auto service.
  name: IVANS Auto Service API
  phrasing_intents:
  - id: get_auto_details_api_v1_auto_details_get
    intent: Get vehicle details by VIN or year, make and model
    question: How do I look up a car's details from its VIN?
  - id: get_makes_api_v1_auto_makes_get
    intent: List vehicle makes for a year
    question: Which car makes are available for a given model year?
  - id: get_models_api_v1_auto_models_get
    intent: List vehicle models for a year and make
    question: What models does a particular make offer in a given year?
  - id: get_years_api_v1_auto_years_get
    intent: List vehicle model years
    question: What model years are available for vehicles?
  phrasing_ops: 4
  slug: ivans-auto-service-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Base Question Set Flow API from IVANS — 1 operation(s) for base question set flow.
  name: IVANS Base Question Set Flow API
  phrasing_intents:
  - id: get_base_question_set_api_v1_forms_base_question_set_get
    intent: Get the base questions for a line of business
    question: What base questions do I need to ask for a given line of business?
  - id: post_base_question_set_api_v1_forms_base_question_set_post
    intent: Validate base questions and evaluate appetite
    question: How do I validate answers to the base questions and see appetite for each risk profile?
  phrasing_ops: 2
  slug: ivans-base-question-set-flow-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The basic-appetite API from IVANS — 1 operation(s) for basic-appetite.
  name: IVANS Basic Appetite API
  phrasing_intents:
  - id: basic_appetite_create
    intent: Check basic appetite for markets and states
    question: Can I check basic appetite across several states for a given NAICS code?
  phrasing_ops: 1
  slug: ivans-basic-appetite-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The basic-appetite-capture API from IVANS — 1 operation(s) for basic-appetite-capture.
  name: IVANS Basic Appetite Capture API
  phrasing_intents:
  - id: basic_appetite_capture_create
    intent: Get basic appetite results for markets and lines of business
    question: Can I get basic appetite results for several lines of business and markets at once?
  phrasing_ops: 1
  slug: ivans-basic-appetite-capture-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Bookrolls API from IVANS — 1 operation(s) for bookrolls.
  name: IVANS Bookrolls API
  phrasing_intents:
  - id: CreateBookrollRequest
    intent: Request a bookroll
    question: How do I request a bookroll for a carrier?
  phrasing_ops: 1
  slug: ivans-bookrolls-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Claims Download API API from IVANS — 1 operation(s) for claims download api.
  name: IVANS Claims Download API
  phrasing_intents:
  - id: processRequest_3
    intent: Download a carrier's claims
    question: Can I pull a carrier's claims for a specific claim number?
  phrasing_ops: 1
  slug: ivans-claims-download-api-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Classic Flow API from IVANS — 3 operation(s) for classic flow.
  name: IVANS Classic Flow API
  phrasing_intents:
  - id: get_basic_appetite_api_v1_forms_basic_appetite_get
    intent: Get the basic appetite form
    question: Which risk profiles are available for a given line of business and market?
  - id: post_basic_appetite_capture_api_v1_basic_appetite_capture_post
    intent: Submit basic appetite capture
    question: How do I submit basic appetite answers for a line of business?
  - id: post_enhanced_appetite_capture_api_v1_enhanced_appetite_capture_post
    intent: Submit enhanced appetite capture
    question: Can I capture enhanced appetite with repeatable field blocks?
  phrasing_ops: 3
  slug: ivans-classic-flow-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The classification-codes API from IVANS — 2 operation(s) for classification-codes.
  name: IVANS Classification Codes API
  phrasing_intents:
  - id: classification_codes_create
    intent: Look up classification codes for a standard
    question: What NAICS codes match a given classification standard?
  - id: classification_codes_retrieve
    intent: Get a classification code by UUID
    question: How do I look up one classification code when I have its UUID?
  phrasing_ops: 2
  slug: ivans-classification-codes-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The classification-standards API from IVANS — 2 operation(s) for classification-standards.
  name: IVANS Classification Standards API
  phrasing_intents:
  - id: classification_standards_list
    intent: List classification standards
    question: What classification standards exist for a given market and line of business?
  - id: classification_standards_retrieve
    intent: Get a classification standard
    question: How do I look up one classification standard by its external ID?
  phrasing_ops: 2
  slug: ivans-classification-standards-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Commission Download API API from IVANS — 2 operation(s) for commission download api.
  name: IVANS Commission Download API
  phrasing_intents:
  - id: processBenefitsCsvRequest
    intent: Upload a benefits CSV for processing
    question: How do I upload a benefits CSV so IVANS can process it?
  - id: processRequest
    intent: Download commission data for a carrier
    question: How do I download commission data for a carrier?
  phrasing_ops: 2
  slug: ivans-commission-download-api-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Configuration API from IVANS — 1 operation(s) for configuration.
  name: IVANS Configuration API
  phrasing_intents:
  - id: getApiConfiguration
    intent: Get the API's configuration
    question: What configuration does this API publish about itself?
  phrasing_ops: 1
  slug: ivans-configuration-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The ConnectionCodes API from IVANS — 1 operation(s) for connectioncodes.
  name: IVANS Connection Codes API
  phrasing_intents:
  - id: getApiConnectionCodes
    intent: List connection codes for IVANS connections
    question: Which connection codes are available for IVANS connections?
  phrasing_ops: 1
  slug: ivans-connectioncodes-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The ConnectionLobs API from IVANS — 1 operation(s) for connectionlobs.
  name: IVANS Connection Lobs API
  phrasing_intents:
  - id: getApiConnectionLobs
    intent: List connection lines of business
    question: Which lines of business can I connect to?
  phrasing_ops: 1
  slug: ivans-connectionlobs-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Connections API from IVANS — 3 operation(s) for connections.
  name: IVANS Connections API
  phrasing_intents:
  - id: getApiOrganizationsByAccountCodeConnectionsByConnectionKey
    intent: Get one connection for an organization
    question: What are the details of a specific connection for my organization?
  - id: getApiOrganizationsByAccountCodeConnections
    intent: List connections for an organization
    question: Which connections does my organization have?
  - id: putApiConnectionsByConnectionKey
    intent: Update an organization connection
    question: Can I change the preference or feedback codes on a connection?
  phrasing_ops: 3
  slug: ivans-connections-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Document Store API API from IVANS — 1 operation(s) for document store api.
  name: IVANS Document Store API
  phrasing_intents:
  - id: getDocumentMetaInfo
    intent: Get a document's file metadata
    question: What file name, size and policy number does a stored document have?
  - id: save
    intent: Store a document and its attachments
    question: How do I upload a policy document with its attachments?
  phrasing_ops: 2
  slug: ivans-document-store-api-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The eDoc Download APIs API from IVANS — 2 operation(s) for edoc download apis.
  name: IVANS eDoc Download APIs API
  phrasing_intents:
  - id: processRequest_2
    intent: Download an eDoc for a transaction
    question: How do I download an eDoc for a transaction I requested?
  - id: processRequestDocument
    intent: Store a document against a transaction
    question: How do I store a document against a transaction?
  phrasing_ops: 2
  slug: ivans-edoc-download-apis-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The enhanced-appetite API from IVANS — 1 operation(s) for enhanced-appetite.
  name: IVANS Enhanced Appetite API
  phrasing_intents:
  - id: enhanced_appetite_create
    intent: Get enhanced appetite results for markets and states
    question: Can I get appetite status for specific states and lines of business?
  phrasing_ops: 1
  slug: ivans-enhanced-appetite-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The enhanced-appetite-capture API from IVANS — 1 operation(s) for enhanced-appetite-capture.
  name: IVANS Enhanced Appetite Capture API
  phrasing_intents:
  - id: enhanced_appetite_capture_create
    intent: Capture enhanced appetite for markets and lines of business
    question: How do I capture enhanced appetite for a customer's lines of business and states?
  phrasing_ops: 1
  slug: ivans-enhanced-appetite-capture-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The FastPath Flow API from IVANS — 1 operation(s) for fastpath flow.
  name: IVANS FastPath Flow API
  phrasing_intents:
  - id: get_fast_path_question_set_api_v1_forms_question_set_fast_path_get
    intent: Get the FastPath risk profile form
    question: What does the FastPath risk profile form look like for a given template?
  phrasing_ops: 1
  slug: ivans-fastpath-flow-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The File Id Retrieval API API from IVANS — 1 operation(s) for file id retrieval api.
  name: IVANS File Id Retrieval API
  phrasing_intents:
  - id: retrieveExchangeFileId
    intent: Get the file ID for an exchange transaction
    question: How do I get the file ID for an IVANS exchange transaction?
  phrasing_ops: 1
  slug: ivans-file-id-retrieval-api-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The FileContents API from IVANS — 3 operation(s) for filecontents.
  name: IVANS File Contents API
  phrasing_intents:
  - id: getApiFilesByIdItemsByIndex
    intent: Get one item's metadata from a file
    question: How do I read a single data item's metadata from a file by its index?
  - id: getApiFilesByIdItems
    intent: List all contents of a file
    question: What data items are in a file?
  - id: getApiFilesByIdTransactionByTransId
    intent: Get a file item by transaction ID
    question: How do I find a file item by its transaction ID?
  phrasing_ops: 3
  slug: ivans-filecontents-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Files API from IVANS — 10 operation(s) for files.
  name: IVANS Files API
  phrasing_intents:
  - id: getApiFilesByIdHistory
    intent: Get the history of a file
    question: How do I see the change history of a file I received?
  - id: getApiFilesByIdMetadata
    intent: Get a file's metadata
    question: What metadata is stored on a file I received?
  - id: getApiFilesById
    intent: Download a received file
    question: How do I download a file I received?
  - id: getApiFiles
    intent: List files in an account mailbox
    question: Which files are in my account mailbox?
  - id: postApiFiles
    intent: Send a file to a trading partner
    question: How do I send a file to one of my trading partners?
  - id: putApiFilesByIdReceived
    intent: Mark a received file as received
    question: How do I confirm I've received a file?
  - id: putApiFilesByIdStatus
    intent: Change a file's status
    question: Can I change a file's status to something other than received?
  - id: getApiV2FilesById
    intent: Download a file (v2)
    question: Is there a v2 endpoint for downloading a received file?
  phrasing_ops: 11
  slug: ivans-files-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The forms API from IVANS — 13 operation(s) for forms.
  name: IVANS Forms API
  phrasing_intents:
  - id: forms_base_question_set_create
    intent: Evaluate answers against a base question set
    question: How do I score a customer's answers against the base questions for a risk profile?
  - id: forms_base_question_set_retrieve
    intent: Get the base question set for lines of business
    question: What questions does a new customer need to answer before I can bind them?
  - id: forms_basic_appetite_list
    intent: Get appetite form and routes for markets
    question: Which route types does each market offer for a line of business?
  - id: forms_bind_retrieve
    intent: Get bind questions for a risk profile
    question: What questions must a customer answer before I bind a policy for a risk profile?
  - id: forms_dynamic_form_retrieve
    intent: Get a data-capturing form for a line of business
    question: What questions should I ask a customer in a given line of business?
  - id: forms_is_eligible_create
    intent: Check eligibility for risk profiles
    question: Is a customer eligible for certain risk profiles based on their answers?
  - id: forms_question_set_retrieve
    intent: Get a question set for risk profiles
    question: What questions does a customer need to answer for a risk profile?
  - id: forms_refer_retrieve
    intent: Get referral questions for a risk profile
    question: What questions do I need to ask before referring a customer to a carrier?
  phrasing_ops: 17
  slug: ivans-forms-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The geos API from IVANS — 5 operation(s) for geos.
  name: IVANS Geos API
  phrasing_intents:
  - id: geos_countries_list
    intent: List countries and subdivisions
    question: Which countries and their subdivisions are in the geos database?
  - id: geos_countries_retrieve
    intent: Get a country by UUID
    question: How do I look up one country by its UUID?
  - id: geos_subdivisions_list
    intent: Search all subdivisions
    question: What subdivisions exist in the geos database?
  - id: geos_us_counties_list
    intent: Search US counties
    question: Which US counties are in the geos database?
  - id: geos_us_states_list
    intent: Search US states
    question: Which US states are in the geos database?
  phrasing_ops: 5
  slug: ivans-geos-api
- baseURL: https://passport.ivans.com
  baseurl_source: contract
  description: The Identity API from IVANS — 1 operation(s) for identity.
  name: IVANS Identity API
  phrasing_intents:
  - id: auth0_reset_password_api_v1_identity_auth0_reset_password__post
    intent: Send a password reset email
    question: How do I send a password reset link to a user?
  - id: auth0_token_api_v1_identity_auth0_token__post
    intent: Get an Auth0 token
    question: How do I get an Auth0 token for a user?
  phrasing_ops: 2
  slug: ivans-identity-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The integrated-application-control API from IVANS — 5 operation(s) for integrated-application-control.
  name: IVANS Integrated Application Control API
  phrasing_intents:
  - id: integrated_application_control_available_risk_profiles_retrieve
    intent: List risk profiles available to my group
    question: Which risk profiles can my integrated application group use?
  - id: integrated_application_control_get_idm_data_retrieve
    intent: Check IDM versions for my app
    question: What current and available IDM versions does my integrated application have?
  - id: integrated_application_control_risk_profiles_group_retrieve
    intent: List apps and risk profiles in my group
    question: Which integrated applications are in my group and what risk profiles are assigned?
  - id: integrated_application_control_risk_profiles_partial_update
    intent: Change risk profiles assigned to my app
    question: Can I change which risk profiles my integrated application uses?
  - id: integrated_application_control_risk_profiles_retrieve
    intent: List risk profiles assigned to my app
    question: What risk profiles are assigned to my integrated application?
  - id: integrated_application_control_update_idm_data_partial_update
    intent: Update the IDM version for my app
    question: Can I update the IDM version my integrated application uses?
  phrasing_ops: 6
  slug: ivans-integrated-application-control-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The internal-segments API from IVANS — 1 operation(s) for internal-segments.
  name: IVANS Internal Segments API
  phrasing_intents:
  - id: segments_list
    intent: List segments
    question: What segments are available in the identification network?
  phrasing_ops: 1
  slug: ivans-internal-segments-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The licenses API from IVANS — 2 operation(s) for licenses.
  name: IVANS Licenses API
  phrasing_intents:
  - id: licenses_create
    intent: Create an insurance license
    question: How do I add a new insurance license for an agent?
  - id: licenses_list
    intent: List insurance licenses
    question: Which insurance licenses do I have access to?
  - id: licenses_retrieve
    intent: Get an insurance license
    question: What are the details of one insurance license?
  - id: licenses_update
    intent: Update an insurance license
    question: How do I change the status of an existing license?
  phrasing_ops: 4
  slug: ivans-licenses-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The lobs API from IVANS — 1 operation(s) for lobs.
  name: IVANS Lobs API
  phrasing_intents:
  - id: lobs_list
    intent: Search lines of business
    question: Which lines of business exist in the identification network?
  phrasing_ops: 1
  slug: ivans-lobs-api
- baseURL: https://api.looker.ivans.com
  baseurl_source: contract
  description: The Looker API from IVANS — 2 operation(s) for looker.
  name: IVANS Looker API
  phrasing_intents:
  - id: schedule_export_api_v1_looker_schedule_export_post
    intent: Schedule a Looker export
    question: How do I schedule a Looker report to be exported automatically?
  - id: task_status_api_v1_looker_task_status_post
    intent: Check a Looker export task
    question: Has my Looker export finished?
  phrasing_ops: 2
  slug: ivans-looker-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Mailboxes API from IVANS — 4 operation(s) for mailboxes.
  name: IVANS Mailboxes API
  phrasing_intents:
  - id: getApiMailboxesByIdNotifyConfigs
    intent: Get a mailbox's notification settings
    question: What notification settings are configured on a mailbox?
  - id: getApiMailboxes
    intent: List mailboxes
    question: Which mailboxes do I have access to?
  - id: getApiOrganizationsByOrganizationIdMailboxes
    intent: List an organization's mailboxes
    question: What mailboxes belong to an organization?
  - id: postApiMailboxesByIdChangePassword
    intent: Change a mailbox password
    question: How do I reset a mailbox password?
  phrasing_ops: 4
  slug: ivans-mailboxes-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The market-bound-status API from IVANS — 1 operation(s) for market-bound-status.
  name: IVANS Market Bound Status API
  phrasing_intents:
  - id: market_bound_status_create
    intent: Mark a quote as sold in a market
    question: How do I record that a quote has been sold in a specific market?
  phrasing_ops: 1
  slug: ivans-market-bound-status-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The market-configurations API from IVANS — 4 operation(s) for market-configurations.
  name: IVANS Market Configurations API
  phrasing_intents:
  - id: market_configurations_contract_codes_retrieve
    intent: List contract codes for a market configuration
    question: Which contract codes are configured for a market configuration?
  - id: market_configurations_create
    intent: Create a market configuration
    question: How do I add a new market configuration?
  - id: market_configurations_list
    intent: List market configurations
    question: Which markets can I access?
  - id: market_configurations_credentials_retrieve
    intent: Get credentials for a market configuration
    question: What credentials are stored for a market configuration?
  - id: market_configurations_partial_update
    intent: Update a market configuration
    question: Can I change the lines of business on an existing market configuration?
  - id: market_configurations_retrieve
    intent: Get a market configuration
    question: How do I look up one market configuration by UUID?
  phrasing_ops: 6
  slug: ivans-market-configurations-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The market-contract-codes API from IVANS — 3 operation(s) for market-contract-codes.
  name: IVANS Market Contract Codes API
  phrasing_intents:
  - id: market_contract_codes_bulk_delete_create
    intent: Delete several market contract codes at once
    question: How do I delete a batch of market contract codes in one request?
  - id: market_contract_codes_create
    intent: Create a market contract code
    question: How do I add a new contract code for an agency or producer?
  - id: market_contract_codes_list
    intent: List market contract codes I can access
    question: Which market contract codes can I see?
  - id: market_contract_codes_destroy
    intent: Delete a market contract code
    question: How do I delete a single contract code I no longer need?
  - id: market_contract_codes_partial_update
    intent: Update a market contract code
    question: Can I change the nickname or code of an existing contract code?
  - id: market_contract_codes_retrieve
    intent: Get a market contract code
    question: What type and code does a specific contract code hold?
  phrasing_ops: 6
  slug: ivans-market-contract-codes-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The market-credentials API from IVANS — 3 operation(s) for market-credentials.
  name: IVANS Market Credentials API
  phrasing_intents:
  - id: market_credentials_create
    intent: Create a market credential
    question: How do I create a credential for a user with access structures?
  - id: market_credentials_list
    intent: List market credentials
    question: Which market credentials do I have access to?
  - id: market_credentials_destroy
    intent: Delete a market credential
    question: How do I delete a credential I no longer need?
  - id: market_credentials_partial_update
    intent: Update a market credential
    question: Can I change the nickname of an existing credential?
  - id: market_credentials_retrieve
    intent: Get a market credential
    question: What access structures and nickname does a credential have?
  - id: market_credentials_secret_retrieve
    intent: Get a credential's username and password
    question: Where do I find the username and password for a credential?
  phrasing_ops: 6
  slug: ivans-market-credentials-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The markets API from IVANS — 2 operation(s) for markets.
  name: IVANS Markets API
  phrasing_intents:
  - id: markets_list
    intent: List markets the tenant can access
    question: Which markets does my integrated application have access to?
  - id: markets_retrieve
    intent: Get one market
    question: What details are available for a single market?
  phrasing_ops: 2
  slug: ivans-markets-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The NAIC API from IVANS — 4 operation(s) for naic.
  name: IVANS NAIC API
  phrasing_intents:
  - id: getApiNAICByNaicCode
    intent: Look up a carrier by NAIC code (v1)
    question: Which carrier is mapped to a given NAIC code in the v1 API?
  - id: getApiNAIC
    intent: List carrier-to-NAIC mappings (v1)
    question: Which carriers have NAIC codes in the v1 API?
  - id: getApiV2NAICByNaicCode
    intent: Look up a company by NAIC code
    question: What is the company NAIC code used for?
  - id: getApiV2NAIC
    intent: List carrier-to-NAIC mappings (v2)
    question: Which carriers have NAIC codes in the v2 API?
  phrasing_ops: 4
  slug: ivans-naic-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The naics-ak API from IVANS — 3 operation(s) for naics-ak.
  name: IVANS Naics Ak API
  phrasing_intents:
  - id: naics_ak_ak_hash_lookup_create
    intent: Look up a NAICS code by AK hash
    question: How do I find the NAICS index for a business from its AK hash?
  - id: naics_ak_list
    intent: Search NAICS indexes
    question: Which NAICS codes match a business description or code?
  - id: naics_ak_retrieve
    intent: Get a NAICS index by UUID
    question: How do I fetch one NAICS index by its UUID?
  phrasing_ops: 3
  slug: ivans-naics-ak-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The naics API from IVANS — 3 operation(s) for naics.
  name: IVANS Naics API
  phrasing_intents:
  - id: naics_ak_hash_lookup_create
    intent: Look up a NAICS code by AK hash
    question: How do I find the NAICS code for a business when I have its AK hash?
  - id: naics_list
    intent: Search NAICS codes
    question: What NAICS codes match a business description or SIC code?
  - id: naics_retrieve
    intent: Get one NAICS code by UUID
    question: How do I fetch a single NAICS code by its UUID?
  phrasing_ops: 3
  slug: ivans-naics-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The ncci API from IVANS — 1 operation(s) for ncci.
  name: IVANS Ncci API
  phrasing_intents:
  - id: ncci_list
    intent: List NCCI four-digit codes
    question: What four-digit NCCI codes are used to classify businesses for workers' comp insurance?
  phrasing_ops: 1
  slug: ivans-ncci-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Notify Configs API from IVANS — 2 operation(s) for notify configs.
  name: IVANS Notify Configs API
  phrasing_intents:
  - id: deleteApiNotifyConfigsByConsumerInfoId
    intent: Remove a mailbox notification config
    question: How do I stop a mailbox from receiving notifications?
  - id: GetNotifyConfig
    intent: Get a mailbox notification config
    question: How do I see the notification settings for a mailbox?
  - id: putApiNotifyConfigsByConsumerInfoId
    intent: Update a mailbox notification config
    question: How do I change the delay or max file list size on a notification config?
  - id: postApiNotifyConfigs
    intent: Register a mailbox for notifications
    question: How do I register a mailbox to receive notifications?
  phrasing_ops: 4
  slug: ivans-notify-configs-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Policy Download APIs API from IVANS — 1 operation(s) for policy download apis.
  name: IVANS Policy Download APIs API
  phrasing_intents:
  - id: translationProcessor
    intent: Translate a carrier policy XML
    question: How do I translate a carrier policy XML into IVANS format?
  phrasing_ops: 1
  slug: ivans-policy-download-apis-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Post Quote Flow API from IVANS — 2 operation(s) for post quote flow.
  name: IVANS Post Quote Flow API
  phrasing_intents:
  - id: get_bind_question_set_api_v1_forms_bind_get
    intent: Get bind questions for a risk profile
    question: What questions do I need to ask a customer before binding coverage?
  - id: get_refer_question_set_api_v1_forms_refer_get
    intent: Get referral questions for a risk profile
    question: Which questions should I ask before referring a risk profile to a carrier?
  phrasing_ops: 2
  slug: ivans-post-quote-flow-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Producers API from IVANS — 6 operation(s) for producers.
  name: IVANS Producers API
  phrasing_intents:
  - id: DeleteProducer
    intent: Remove a producer by ID
    question: How do I delete a producer when I only know its producer ID?
  - id: GetProducerById
    intent: Look up a producer by ID
    question: How do I get the details of a producer when I only have its producer ID?
  - id: PatchProducer
    intent: Update some fields on a producer
    question: How do I change just the contract number on a producer?
  - id: PutProducer
    intent: Replace a producer's details
    question: How do I overwrite all the information on a producer?
  - id: DeleteProducerByOrg
    intent: Remove a producer for an organization
    question: How do I delete a producer code under my organization's account?
  - id: GetProducerByOrg
    intent: Look up a producer by code for an organization
    question: How do I find a producer code assigned to an agency for my organization?
  - id: PutProducerByOrg
    intent: Replace a producer for an organization
    question: How do I overwrite a producer code under my organization's account?
  - id: GetProducers
    intent: List producers assigned to an agency
    question: Which producers are assigned to a given agency?
  phrasing_ops: 12
  slug: ivans-producers-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The product-releases API from IVANS — 1 operation(s) for product-releases.
  name: IVANS Product Releases API
  phrasing_intents:
  - id: product_releases_list
    intent: List products in appetite for a market and line of business
    question: Which products are in appetite for a given market and line of business?
  phrasing_ops: 1
  slug: ivans-product-releases-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The risk-profiles API from IVANS — 1 operation(s) for risk-profiles.
  name: IVANS Risk Profiles API
  phrasing_intents:
  - id: risk_profiles_list
    intent: List risk profiles
    question: Which risk profiles can I access for my lines of business?
  phrasing_ops: 1
  slug: ivans-risk-profiles-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Routes API from IVANS — 2 operation(s) for routes.
  name: IVANS Routes API
  phrasing_intents:
  - id: getApiMailboxesByIdRoutes
    intent: List a mailbox's routes
    question: Which routes are set up for a particular mailbox?
  - id: getApiRoutes
    intent: List all mailbox routes
    question: What mailbox routes are available across the account?
  phrasing_ops: 2
  slug: ivans-routes-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The schema API from IVANS — 1 operation(s) for schema.
  name: IVANS Schema API
  phrasing_intents:
  - id: schema_retrieve
    intent: Get the OpenAPI schema for the API
    question: Where can I download the OpenAPI schema for the IVANS Identification Network API?
  phrasing_ops: 1
  slug: ivans-schema-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The structures API from IVANS — 1 operation(s) for structures.
  name: IVANS Structures API
  phrasing_intents:
  - id: structures_list
    intent: List my structures
    question: Which structures do I have in the Identification Network?
  phrasing_ops: 1
  slug: ivans-structures-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Submission API from IVANS — 4 operation(s) for submission.
  name: IVANS Submission API
  phrasing_intents:
  - id: bind_submission_api_v1_forms_submission_bind_post
    intent: Bind a quote through the IDP
    question: How do I bind a carrier quote through the IDP?
  - id: fast_path_submission_api_v1_forms_submission_fast_path_post
    intent: Fast-path submit a quote to a carrier
    question: Can I submit a quote on the fast path using specific templates?
  - id: post_submission_api_v1_forms_submission_post
    intent: Submit a quote to a carrier
    question: How do I send a new quote submission to a carrier through the platform?
  - id: refer_submission_api_v1_forms_submission_refer_post
    intent: Refer a quote through the IDP
    question: How do I refer a quote to a carrier through the IDP?
  phrasing_ops: 4
  slug: ivans-submission-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Support API from IVANS — 5 operation(s) for support.
  name: IVANS Support API
  phrasing_intents:
  - id: convert_json_schema_to_api_format_api_v1_json_schema_to_api_post
    intent: Convert a JSON Schema to API format
    question: How do I turn a JSON Schema into the API format?
  - id: get_passport_risk_profiles_api_v1_risk_profiles_passport_get
    intent: List Passport risk profiles
    question: Which Passport risk profiles exist?
  - id: get_risk_profile_diff_api_v1_risk_profiles_diff_get
    intent: Compare two risk profiles
    question: What's different between two risk profiles?
  - id: get_risk_profile_json_schema_api_v1_risk_profiles__risk_profile_uuid__json_schema_get
    intent: Get a risk profile's JSON schema
    question: What JSON schema does a risk profile use?
  - id: get_risk_profile_lineage_api_v1_risk_profiles_lineage_post
    intent: Get the lineage of risk profiles
    question: How are a set of risk profiles related?
  phrasing_ops: 5
  slug: ivans-support-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Token API API from IVANS — 1 operation(s) for token api.
  name: IVANS Token API
  phrasing_intents:
  - id: getAuthToken
    intent: Get a token for download operations
    question: How do I get a token to use with all my download operations?
  phrasing_ops: 1
  slug: ivans-token-api-api
- baseURL: https://distribution.ivansinsurance.com
  baseurl_source: contract
  description: The Token API from IVANS — 1 operation(s) for token.
  name: IVANS Token API
  phrasing_intents:
  - id: token
    intent: Get a platform authentication token
    question: How do I get an access token to call the platform API?
  phrasing_ops: 1
  slug: ivans-token-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Trading Partners API from IVANS — 3 operation(s) for trading partners.
  name: IVANS Trading Partners API
  phrasing_intents:
  - id: DeletePartner
    intent: Remove a trading partnership
    question: How do I end a trading partnership?
  - id: GetPartner
    intent: Get a trading partner
    question: What details are stored for one trading partner?
  - id: GetPartners
    intent: List trading partners
    question: Which trading partners do I have?
  - id: PostPartner
    intent: Create a trading partnership
    question: How do I set up a new trading partnership?
  - id: getApiV2Partners
    intent: List trading partners (v2)
    question: Which partners can I see through the v2 partners list?
  phrasing_ops: 5
  slug: ivans-trading-partners-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The users API from IVANS — 3 operation(s) for users.
  name: IVANS Users API
  phrasing_intents:
  - id: users_files_upload_create
    intent: Upload a file for a user
    question: How do I upload a file for a user?
  - id: users_list
    intent: List users in the tenant
    question: Which users belong to my tenant?
  - id: users_partial_update
    intent: Update a user's details
    question: How do I change a user's name or email?
  - id: users_retrieve
    intent: Get a user
    question: What are the details of a specific user?
  phrasing_ops: 4
  slug: ivans-users-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The UserTypes API from IVANS — 1 operation(s) for usertypes.
  name: IVANS User Types API
  phrasing_intents:
  - id: getApiUserTypes
    intent: List user types and roles
    question: What user types and roles are available in IVANS?
  phrasing_ops: 1
  slug: ivans-usertypes-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The utils API from IVANS — 4 operation(s) for utils.
  name: IVANS Utils API
  phrasing_intents:
  - id: utils_enums_retrieve
    intent: List choice field values
    question: What label and value does each choice field use?
  - id: utils_form_field_types_retrieve
    intent: Describe form field types
    question: What JSON data type does each form field expect?
  - id: utils_suggest_configuration_create
    intent: Suggest a configuration for GUIDs
    question: Can I suggest a configuration for a list of GUIDs?
  - id: utils_suggest_create
    intent: Suggest the best value for a field
    question: Can Marco Polo suggest the best option for a value list?
  phrasing_ops: 4
  slug: ivans-utils-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The WarpCarrierProduct API from IVANS — 2 operation(s) for warpcarrierproduct.
  name: IVANS Warp Carrier Product API
  phrasing_intents:
  - id: GetCarrierProduct
    intent: Get a Warp carrier product
    question: What does a particular Warp carrier product look like?
  - id: PutCarrierProduct
    intent: Update a Warp carrier product
    question: How do I change the name or admin of an existing Warp carrier product?
  - id: PostCarrierProduct
    intent: Add a Warp carrier product
    question: How do I add a new carrier product to Warp?
  phrasing_ops: 3
  slug: ivans-warpcarrierproduct-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The WarpClientCommand API from IVANS — 4 operation(s) for warpclientcommand.
  name: IVANS Warp Client Command API
  phrasing_intents:
  - id: GetClientCommand
    intent: List a client's Warp commands
    question: What Warp commands are set up for a client?
  - id: PostClientCommand
    intent: Add a Warp command for a client
    question: How do I add a new Warp command for a client?
  - id: PutClientCommandFromClientCommands
    intent: Update a client's Warp command (clientCommands path)
    question: Can I change a client's Warp command through the clientCommands path?
  - id: PutClientCommandFromClients
    intent: Update a client's Warp command (clients path)
    question: Can I edit a client's Warp command through the clients path?
  phrasing_ops: 4
  slug: ivans-warpclientcommand-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The WarpClients API from IVANS — 1 operation(s) for warpclients.
  name: IVANS Warp Clients API
  phrasing_intents:
  - id: GetTransactionTypes
    intent: List transaction types configured for a carrier
    question: Which transaction types has a client configured for a carrier?
  phrasing_ops: 1
  slug: ivans-warpclients-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The WarpCommand API from IVANS — 2 operation(s) for warpcommand.
  name: IVANS Warp Command API
  phrasing_intents:
  - id: GetCommand
    intent: Get a warp command
    question: What is the origin, target and launch time of a warp command?
  - id: PutCommand
    intent: Update a Warp Command
    question: How do I deactivate a Warp Command?
  - id: PostCommand
    intent: Add a Warp Command
    question: How do I create a new Warp Command?
  phrasing_ops: 3
  slug: ivans-warpcommand-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The WarpDebugs API from IVANS — 1 operation(s) for warpdebugs.
  name: IVANS Warp Debugs API
  phrasing_intents:
  - id: GetWarpDebugList
    intent: Get debug files for a client session
    question: How do I download the debug files a client sent for a session?
  phrasing_ops: 1
  slug: ivans-warpdebugs-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The WarpNAICProduct API from IVANS — 3 operation(s) for warpnaicproduct.
  name: IVANS Warp NAIC Product API
  phrasing_intents:
  - id: DeleteNaic
    intent: Remove an NAIC from a product
    question: How do I remove an NAIC from a product?
  - id: GetNaicList
    intent: Get NAICs for a product
    question: Which NAIC codes are assigned to a product?
  - id: PutNaicProduct
    intent: Update a product's NAIC
    question: How do I change the NAIC on a product?
  - id: GetProduct
    intent: Get products for a NAIC
    question: Which products use a given NAIC?
  - id: PostNaicProduct
    intent: Add a product with an NAIC
    question: How do I add a new product with an NAIC code?
  phrasing_ops: 5
  slug: ivans-warpnaicproduct-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The WarpTransaction API from IVANS — 1 operation(s) for warptransaction.
  name: IVANS Warp Transaction API
  phrasing_intents:
  - id: postApiWarpTransactionByClientID
    intent: Send a Warp transaction request
    question: How do I send a Warp transaction to the server for a client?
  phrasing_ops: 1
  slug: ivans-warptransaction-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Accounts API from IVANS — 1 operation(s) for accounts.
  name: IVANS Accounts API
  phrasing_intents:
  - id: get_accounts_by_organization_api_v1_accounts_by_organizations_get
    intent: Get accounts for organizations
    question: Which accounts belong to a given set of external organizations?
  phrasing_ops: 1
  slug: ivans-accounts-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Auth0 API from IVANS — 4 operation(s) for auth0.
  name: IVANS Auth0 API
  phrasing_intents:
  - id: update_user_attributes_api_v1_auth0_users__user_id__user_attributes_patch
    intent: Update a user's attributes
    question: How do I set a user's MFA setting or services in Auth0?
  - id: enroll_mfa_api_v1_auth0_users_enroll_mfa_get
    intent: Get the MFA enrollment link for a user
    question: Where does a user enroll their multi-factor authentication?
  - id: reset_mfa_api_v1_auth0_users__user_id__reset_mfa_patch
    intent: Reset a user's MFA
    question: How do I clear a user's multi-factor authentication?
  - id: home_realm_discovery_api_v1_auth0_home_realm_discovery_get
    intent: Find a user's home realm
    question: Which identity provider should a user sign in to?
  phrasing_ops: 4
  slug: ivans-auth0-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Bookroll API from IVANS — 1 operation(s) for bookroll.
  name: IVANS Bookroll API
  phrasing_intents:
  - id: get_exchange_to_ask_kodiak_owner_mapping_api_v1_bookroll_owner_mapping_get
    intent: Map carriers to Ask Kodiak owners
    question: Which Ask Kodiak owner handles carriers 100 and 200?
  phrasing_ops: 1
  slug: ivans-bookroll-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Dynamic Renderer API from IVANS — 1 operation(s) for dynamic renderer.
  name: IVANS Dynamic Renderer API
  phrasing_intents:
  - id: get_rendering_config_api_v1_dynamic_renderer__get
    intent: Get the dynamic rendering config for a file
    question: How do I fetch the dynamic rendering config for a passport template file?
  phrasing_ops: 1
  slug: ivans-dynamic-renderer-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Dynamic Renderer v2 API from IVANS — 1 operation(s) for dynamic renderer v2.
  name: IVANS Dynamic Renderer v2 API
  phrasing_intents:
  - id: get_rendering_config_api_v2_dynamic_renderer__get
    intent: Get the dynamic rendering config
    question: What dynamic rendering config is used for a given filename?
  phrasing_ops: 1
  slug: ivans-dynamic-renderer-v2-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Organizations API from IVANS — 5 operation(s) for organizations.
  name: IVANS Organizations API
  phrasing_intents:
  - id: list_organizations_api_v1_organizations__get
    intent: List all organizations
    question: Which organizations exist in Ivans Identity?
  - id: get_organization_accounts_api_v1_organizations__org_id__accounts_get
    intent: List an organization's accounts
    question: Which accounts belong to a given organization?
  - id: get_organization_product_profiles_api_v1_organizations__org_id__product_profiles_get
    intent: List an organization's product profiles
    question: What product profiles are configured for an organization?
  - id: get_organizations_api_v1_organizations_search_get
    intent: Search organizations by name or external ID
    question: How do I find an organization by its name or external ID?
  - id: get_organization_api_v1_organizations__org_id__get
    intent: Get an organization
    question: How do I fetch one organization's details?
  phrasing_ops: 5
  slug: ivans-organizations-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Product Groups API from IVANS — 1 operation(s) for product groups.
  name: IVANS Product Groups API
  phrasing_intents:
  - id: get_product_groups_api_v1_product_groups__get
    intent: List product groups
    question: Which product groups are available for my Ivans identity?
  phrasing_ops: 1
  slug: ivans-product-groups-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Product Profiles API from IVANS — 7 operation(s) for product profiles.
  name: IVANS Product Profiles API
  phrasing_intents:
  - id: list_product_profiles_api_v1_product_profiles__get
    intent: List product profiles
    question: Which product profiles are configured for my organization?
  - id: create_product_profile_api_v1_product_profiles__post
    intent: Create a product profile
    question: How do I create a product profile for a new product?
  - id: update_product_profile_api_v1_product_profiles__product_profile_id__patch
    intent: Update a product profile
    question: Can I rename an existing product profile?
  - id: get_product_profile_api_v1_product_profiles__product_profile_id__get
    intent: Get a product profile
    question: What product and organization does a product profile link?
  - id: activate_product_profile_api_v1_product_profiles__product_profile_id__activate_patch
    intent: Activate a product profile
    question: How do I turn on a product profile so it can be used?
  - id: deactivate_product_profile_api_v1_product_profiles__product_profile_id__deactivate_patch
    intent: Deactivate a product profile
    question: How do I stop a product profile from being used?
  - id: get_product_profile_users_api_v1_product_profiles__product_profile_id__users_get
    intent: List users on a product profile
    question: Who has access to a product profile?
  - id: add_user_to_product_profile_api_v1_product_profiles__product_profile_id__user_put
    intent: Add a user to a product profile
    question: How do I give a user access to a product profile?
  phrasing_ops: 9
  slug: ivans-product-profiles-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Products API from IVANS — 2 operation(s) for products.
  name: IVANS Products API
  phrasing_intents:
  - id: get_products_api_v1_products__get
    intent: List passport products
    question: Which passport products are available?
  - id: get_product_profile_schema_by_product_api_v1_products__product_id__product_profile_schema_get
    intent: Get a product's profile schema
    question: What fields does a passport product require?
  phrasing_ops: 2
  slug: ivans-products-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Saved Filters API from IVANS — 2 operation(s) for saved filters.
  name: IVANS Saved Filters API
  phrasing_intents:
  - id: list_saved_filters_api_v1_saved_filters__get
    intent: List my saved filters
    question: Which saved filters do I have?
  - id: create_saved_filter_api_v1_saved_filters__post
    intent: Save a new filter
    question: How do I save a filter so I can reuse it?
  - id: update_saved_filter_api_v1_saved_filters__id__patch
    intent: Rename or change a saved filter
    question: Can I change the name or content of a saved filter?
  - id: delete_saved_filter_api_v1_saved_filters__id__delete
    intent: Delete a saved filter
    question: Can I remove a saved filter I no longer use?
  phrasing_ops: 4
  slug: ivans-saved-filters-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The User Management API from IVANS — 13 operation(s) for user management.
  name: IVANS User Management API
  phrasing_intents:
  - id: sync_mfa_status_api_v1_user_sync_mfa_post
    intent: Sync a user's MFA status
    question: How do I sync the multi-factor authentication status of a user?
  - id: get_roles_api_v1_user_roles_get
    intent: List user roles
    question: What roles exist in Passport?
  - id: get_self_api_v1_user_self_get
    intent: Get the signed-in user
    question: Who am I logged in as?
  - id: update_self_api_v1_user_self_patch
    intent: Update my own user profile
    question: How do I change my first and last name?
  - id: link_sso_identity_api_v1_user_link_sso_identity_post
    intent: Start linking an SSO account
    question: How do I link a user's existing SSO account to Passport?
  - id: link_sso_callback_api_v1_user_link_sso_callback_get
    intent: Complete an SSO account link
    question: How do I finish linking an SSO account after the user authenticates?
  - id: create_user_from_sso_api_v1_user_create_from_sso_post
    intent: Create a user from an SSO token
    question: How do I create a Passport user from an SSO login token?
  - id: list_product_profiles_for_self_api_v1_user_self_product_profiles__get
    intent: List my product profiles
    question: Which product profiles can I access?
  phrasing_ops: 15
  slug: ivans-user-management-api
- baseURL: https://passport.ivans.com
  baseurl_source: declared
  description: The Webhooks API from IVANS — 1 operation(s) for webhooks.
  name: IVANS Webhooks API
  phrasing_intents:
  - id: handle_user_event_api_v1_webhooks_auth0_user_events__post
    intent: Send an Auth0 user event to Ivans
    question: How do I forward an Auth0 user event to Ivans for identity processing?
  phrasing_ops: 1
  slug: ivans-webhooks-api
- baseURL: https://distribution-staging.ivansinsurance.com
  baseurl_source: declared
  description: The Agencies API from IVANS — 3 operation(s) for agencies.
  name: IVANS Agencies API
  phrasing_intents:
  - id: getApiAgencies
    intent: List agencies in the IVANS system
    question: Which agencies are registered in the IVANS system?
  - id: agencies_create
    intent: Register a new agency
    question: How do I register a new agency with IVANS?
  - id: agencies_list
    intent: List agencies accessible to the user
    question: Which agencies can I see as a service level user?
  - id: agencies_retrieve
    intent: Get an agency
    question: What are the details of a specific agency?
  - id: agencies_update
    intent: Update an agency
    question: How do I deactivate an agency?
  phrasing_ops: 5
  slug: ivans-agencies-api
artifact_total: 181
common:
- group: other
  href: https://artifacts.apis.io/ivans/capabilities/ivans-capability-edges.yml
  title: IVANS Business Capability Map
  type: CapabilityMap
  url: capabilities/ivans-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ivans/agentic-access/ivans-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ivans-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ivans/rules/ivans-rules.yml
  title: ''
  type: Spectral
  url: rules/ivans-rules.yml
- group: design
  href: https://artifacts.apis.io/ivans/json-ld/ivans-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ivans-context.jsonld
- group: design
  href: https://artifacts.apis.io/ivans/vocabulary/ivans-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ivans-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ivans/data-model/ivans-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ivans-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ivans.com/security
- group: auth
  href: https://artifacts.apis.io/ivans/security/ivans-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ivans-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ivans/errors/ivans-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ivans-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ivans/conformance/ivans-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ivans-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ivans/llms/ivans-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ivans-llms.txt
- group: auth
  href: https://artifacts.apis.io/ivans/well-known/ivans-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ivans-status-security.txt
- group: agent
  href: https://artifacts.apis.io/ivans/well-known/ivans-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ivans-well-known.yml
- group: other
  href: https://artifacts.apis.io/ivans/hosts/ivans-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ivans-hosts.yml
- group: other
  href: https://artifacts.apis.io/ivans/vendors/ivans-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ivans-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ivans/scopes/ivans-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ivans-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ivans/authentication/ivans-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ivans-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ivans/security/ivans-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ivans-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ivans/security/ivans-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ivans-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ivans/security/ivans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ivans-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ivans.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ivans.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.ivans.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.ivans.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://api.ivans.com/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.ivans.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.ivans.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ivans.com/
- group: start
  title: ''
  type: Login
  url: https://api.ivans.com/login?redirect_uri=/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ivans.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ivans.com/terms-of-use/
- group: auth
  title: ''
  type: Authentication
  url: https://api.ivans.com/docs/authentication
- group: other
  href: https://artifacts.apis.io/ivans/compliance/ivans-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ivans-compliance.yml
created: '2026-10-13'
description: IVANS (Ivans Insurance Solutions) connects insurance carriers, MGAs and agencies with data exchange, download, distribution and market-access products. Its developer portal at api.ivans.com publishes REST API references for the Ivans Distribution Platform (FastIDP), Identification Network, IVANS Exchange (v1-v3), Translation, Download, Insights and Passport, with OAuth token-based authentication.
image: https://www.ivans.com/globalassets/all-images/ivans-press-release-1200x630.png
json_schemas:
- name: AgencyResponse
  property_count: 22
  slug: ivans-agency-response
- name: AgentDetail
  property_count: 11
  slug: ivans-agent-detail
- name: AgentWriteRequest
  property_count: 10
  slug: ivans-agent-write-request
- name: AmsProductResponse
  property_count: 3
  slug: ivans-ams-product-response
- name: AmsProviderResponse
  property_count: 5
  slug: ivans-ams-provider-response
- name: AmsVersionDetails
  property_count: 5
  slug: ivans-ams-version-details
- name: AmsVersion
  property_count: 3
  slug: ivans-ams-version
- name: AutoFieldOptionsResponse
  property_count: 3
  slug: ivans-auto-field-options-response
- name: BasicAppetiteCaptureRequest
  property_count: 3
  slug: ivans-basic-appetite-capture-request
- name: BasicAppetiteRequest
  property_count: 4
  slug: ivans-basic-appetite-request
- name: Body_auth0_token_api_v1_identity_auth0_token__post
  property_count: 4
  slug: ivans-body-auth0-token-api-v1-identity-auth0-token-post
- name: BookrollRequestRequest
  property_count: 19
  slug: ivans-bookroll-request-request
- name: CarrierNaicGroupV2
  property_count: 2
  slug: ivans-carrier-naic-group-v2
- name: ClaimsDownloadRequest
  property_count: 22
  slug: ivans-claims-download-request
- name: ClassicQuotePayload
  property_count: 4
  slug: ivans-classic-quote-payload
- name: ClassificationCodeSearchRequest
  property_count: 3
  slug: ivans-classification-code-search-request
- name: ClassificationStandardDetail
  property_count: 5
  slug: ivans-classification-standard-detail
- name: ConnectionCode
  property_count: 3
  slug: ivans-connection-code
- name: ConnectionLob
  property_count: 4
  slug: ivans-connection-lob
- name: Connection
  property_count: 15
  slug: ivans-connection
- name: ConsumerInfoRegistration
  property_count: 7
  slug: ivans-consumer-info-registration
- name: ConsumerInfo
  property_count: 8
  slug: ivans-consumer-info
- name: Country
  property_count: 9
  slug: ivans-country
- name: CsvResponse
  property_count: 4
  slug: ivans-csv-response
- name: DocumentMeta
  property_count: 10
  slug: ivans-document-meta
- name: DocumentStoreReq
  property_count: 8
  slug: ivans-document-store-req
- name: DownloadResponse
  property_count: 4
  slug: ivans-download-response
- name: EdocReq
  property_count: 14
  slug: ivans-edoc-req
- name: EdocResponse
  property_count: 5
  slug: ivans-edoc-response
- name: EnhancedAppetiteCaptureRequest
  property_count: 3
  slug: ivans-enhanced-appetite-capture-request
- name: EnhancedAppetiteRequest
  property_count: 5
  slug: ivans-enhanced-appetite-request
- name: FastPathFormResponse
  property_count: 2
  slug: ivans-fast-path-form-response
- name: FastPathSubmissionRequestPayload
  property_count: 5
  slug: ivans-fast-path-submission-request-payload
- name: FileContent
  property_count: 23
  slug: ivans-file-content
- name: FileIdResponse
  property_count: 1
  slug: ivans-file-id-response
- name: FileMetadata
  property_count: 15
  slug: ivans-file-metadata
- name: FilePaginatedFiltered
  property_count: 26
  slug: ivans-file-paginated-filtered
- name: FileWithContentTypeAndStatus
  property_count: 13
  slug: ivans-file-with-content-type-and-status
- name: InsuranceLicenseRequest
  property_count: 10
  slug: ivans-insurance-license-request
- name: MailboxPassword
  property_count: 1
  slug: ivans-mailbox-password
- name: MailboxSummaryPaginatedResultList
  property_count: 2
  slug: ivans-mailbox-summary-paginated-result-list
- name: market_bound_status_available_responses
  property_count: 1
  slug: ivans-market-bound-status-available-responses
- name: MarketBoundStatusRequest
  property_count: 3
  slug: ivans-market-bound-status-request
- name: MarketConfigurationCreateRequest
  property_count: 2
  slug: ivans-market-configuration-create-request
- name: MarketConfiguration
  property_count: 8
  slug: ivans-market-configuration
- name: MarketContractCodeBulkDeleteRequest
  property_count: 1
  slug: ivans-market-contract-code-bulk-delete-request
- name: MarketContractCodeCreateRequest
  property_count: 8
  slug: ivans-market-contract-code-create-request
- name: MarketContractCodeDetail
  property_count: 13
  slug: ivans-market-contract-code-detail
- name: MarketCredentialCreateRequest
  property_count: 6
  slug: ivans-market-credential-create-request
- name: MarketCredential
  property_count: 9
  slug: ivans-market-credential
- name: MarketCredentialSecret
  property_count: 5
  slug: ivans-market-credential-secret
- name: MarketDetail
  property_count: 11
  slug: ivans-market-detail
- name: NAICSIndexAKLookupRequest
  property_count: 1
  slug: ivans-naicsindex-aklookup-request
- name: NAICSIndexDetail
  property_count: 5
  slug: ivans-naicsindex-detail
- name: NAICSIndex
  property_count: 4
  slug: ivans-naicsindex
- name: OrganizationMailbox
  property_count: 5
  slug: ivans-organization-mailbox
- name: PaginatedClassificationCodeDetailList
  property_count: 4
  slug: ivans-paginated-classification-code-detail-list
- name: PaginatedClassificationCodeDetailWithRelatedList
  property_count: 4
  slug: ivans-paginated-classification-code-detail-with-related-list
- name: PaginatedClassificationStandardList
  property_count: 4
  slug: ivans-paginated-classification-standard-list
- name: PaginatedCountryList
  property_count: 4
  slug: ivans-paginated-country-list
- name: PaginatedLineOfBusinessList
  property_count: 4
  slug: ivans-paginated-line-of-business-list
- name: PaginatedMarketConfigContractCodeDetailList
  property_count: 4
  slug: ivans-paginated-market-config-contract-code-detail-list
- name: PaginatedMarketConfigCredentialList
  property_count: 4
  slug: ivans-paginated-market-config-credential-list
- name: PaginatedMarketConfigurationList
  property_count: 4
  slug: ivans-paginated-market-configuration-list
- name: PaginatedMarketContractCodeDetailList
  property_count: 4
  slug: ivans-paginated-market-contract-code-detail-list
- name: PaginatedMarketCredentialList
  property_count: 4
  slug: ivans-paginated-market-credential-list
- name: PaginatedMarketListList
  property_count: 4
  slug: ivans-paginated-market-list-list
- name: PaginatedNAICSIndexList
  property_count: 4
  slug: ivans-paginated-naicsindex-list
- name: PaginatedNCCIClassificationCodeDetailList
  property_count: 4
  slug: ivans-paginated-ncciclassification-code-detail-list
- name: PaginatedRiskProfileReadOnlyWithAnalyzerInfoList
  property_count: 4
  slug: ivans-paginated-risk-profile-read-only-with-analyzer-info-list
- name: PaginatedSegmentListList
  property_count: 4
  slug: ivans-paginated-segment-list-list
- name: PaginatedStructureList
  property_count: 4
  slug: ivans-paginated-structure-list
- name: PaginatedSubdivisionList
  property_count: 4
  slug: ivans-paginated-subdivision-list
- name: PaginatedUSCountyList
  property_count: 4
  slug: ivans-paginated-uscounty-list
- name: PaginatedUSStateList
  property_count: 4
  slug: ivans-paginated-usstate-list
- name: Partner
  property_count: 8
  slug: ivans-partner
- name: PatchedMarketConfigurationUpdateRequest
  property_count: 6
  slug: ivans-patched-market-configuration-update-request
- name: PatchedMarketContractCodeCreateRequest
  property_count: 8
  slug: ivans-patched-market-contract-code-create-request
- name: PatchedMarketCredentialCreateRequest
  property_count: 6
  slug: ivans-patched-market-credential-create-request
- name: ProducerUpdateRequest
  property_count: 10
  slug: ivans-producer-update-request
- name: ProductRelease
  property_count: 4
  slug: ivans-product-release
- name: QuotePayload
  property_count: 2
  slug: ivans-quote-payload
- name: RecordCountResult
  property_count: 1
  slug: ivans-record-count-result
- name: RiskProfileDiff
  property_count: 4
  slug: ivans-risk-profile-diff
- name: RiskProfileReadOnly
  property_count: 10
  slug: ivans-risk-profile-read-only
- name: Route
  property_count: 2
  slug: ivans-route
- name: SubmissionRequestPayload
  property_count: 4
  slug: ivans-submission-request-payload
- name: SubmissionResponse
  property_count: 5
  slug: ivans-submission-response
- name: TokenReq
  property_count: 2
  slug: ivans-token-req
- name: TranslationPayload
  property_count: 2
  slug: ivans-translation-payload
- name: UniversalMarketList
  property_count: 6
  slug: ivans-universal-market-list
jsonld:
- class_count: 120
  name: Ivans Context
  property_count: 301
  slug: ivans-context
layout: provider
modified: '2026-10-13'
name: IVANS
nav: Providers
network: true
overview: 'IVANS publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 82 APIs, including Agents API, All Markets API, Ams Products API, and 79 more. Tagged areas include Company, Insurance, Data Exchange, Insurance Distribution, and Agencies.


  The IVANS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IVANS''s developer surface includes authentication, documentation, getting-started guide, API reference, changelog, engineering blog, and 27 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: IVANS API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 4
    warn: 4
  slug: ivans-rules
scopes:
- name: IVANS Scopes
  scope_count: 4
  slug: ivans-scopes
  summary_line: 4 scopes · password
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 16.6
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.08
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 51.2
    discoverability: 89.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 61.0
      derived: 1
      marker_coverage: 100.0
      total: 82
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/ivans/ivans-2026-11-03T134109.png
security:
- kind: authentication
  name: IVANS Authentication
  slug: ivans-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: IVANS Domain Security
  slug: ivans-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IVANS Vulnerability Disclosure
  slug: ivans-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: IVANS Trust Center
  slug: ivans-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
slug: ivans
tags:
- Company
- Insurance
- Data Exchange
- Insurance Distribution
- Agencies
- Carrier
website: https://www.ivans.com
---
