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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 2
  name: NielsenIQ Agentic Access
  operation_count: 63
  slug: nielseniq-agentic-access
  summary_line: 63 operations · 36 acting · 2 human-in-the-loop
api_count: 20
apis:
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: The Batches API from NielsenIQ — 3 operation(s) for batches.
  name: NielsenIQ Batches API
  phrasing_intents:
  - id: 688cd23dbe4114127cd8747f
    intent: List OpenAI batches
    question: Which OpenAI batches have been run on my resource?
  - id: 688cd23dbe4114127cd87480
    intent: Run a batch of requests
    question: How do I send a large batch of requests to OpenAI?
  - id: 688cd23dbe4114127cd87481
    intent: Get an OpenAI batch
    question: What is the status of one OpenAI batch?
  - id: 688cd23dbe4114127cd87482
    intent: Cancel an OpenAI batch
    question: Can I stop a batch that is still processing?
  phrasing_ops: 4
  slug: nielseniq-batches-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: BDA Meta Data Controller
  name: NielsenIQ Bdametadata Controller API
  phrasing_intents:
  - id: getCataloguesRespUsingPOST
    intent: List available data catalogues
    question: What data catalogues are available to me in the Buy Data Access metadata?
  phrasing_ops: 1
  slug: nielseniq-bdametadata-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARBARTER Controller
  name: NielsenIQ Cdarbarter Controller API
  phrasing_intents:
  - id: postBarterRespUsingPOST
    intent: Send a barter response
    question: How do I send a barter response back to the barter service?
  phrasing_ops: 1
  slug: nielseniq-cdarbarter-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARBARTER ControllerApi
  name: NielsenIQ Cdarbarter Controllerapi API
  phrasing_intents:
  - id: postBarterRespUsingPOSTApi
    intent: Send a barter response
    question: How do I send a barter response back to the barter service?
  phrasing_ops: 1
  slug: nielseniq-cdarbarter-controllerapi-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARECOLLECTION Controller
  name: NielsenIQ Cdarecollection Controller API
  phrasing_intents:
  - id: getEcollectionRespUsingGET
    intent: Get a vendor report response
    question: How do I fetch the response for a vendor report?
  phrasing_ops: 1
  slug: nielseniq-cdarecollection-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARECOLLECTION ControllerApi
  name: NielsenIQ Cdarecollection Controllerapi API
  phrasing_intents:
  - id: getEcollectionRespUsingGETApi
    intent: Get a vendor report
    question: How do I fetch a vendor report for a client?
  phrasing_ops: 1
  slug: nielseniq-cdarecollection-controllerapi-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARGETTOKEN Controller
  name: NielsenIQ Cdargettoken Controller API
  phrasing_intents:
  - id: postGettokenRespUsingPOST
    intent: Get an auth token for an external vendor
    question: How does an external vendor get an auth token to call NielsenIQ?
  phrasing_ops: 1
  slug: nielseniq-cdargettoken-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARGETTOKENPRODNA Controller
  name: NielsenIQ Cdargettokenprodna Controller API
  phrasing_intents:
  - id: postGettokenprodnaRespUsingPOST
    intent: Get a vendor authentication token
    question: How do I get an auth token for an external vendor?
  phrasing_ops: 1
  slug: nielseniq-cdargettokenprodna-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARGNIC Controller
  name: NielsenIQ Cdargnic Controller API
  phrasing_intents:
  - id: postGnicRespUsingPOST
    intent: Send a GNIC response
    question: How do I send a GNIC response back to the vendor service?
  phrasing_ops: 1
  slug: nielseniq-cdargnic-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARGNIC ControllerApi
  name: NielsenIQ Cdargnic Controllerapi API
  phrasing_intents:
  - id: postGnicRespUsingPOSTApi
    intent: Send a GNIC response to Nielsen IQ
    question: How do I send a GNIC response back to Nielsen IQ?
  phrasing_ops: 1
  slug: nielseniq-cdargnic-controllerapi-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARGNICUS Controller
  name: NielsenIQ Cdargnicus Controller API
  phrasing_intents:
  - id: postGnicUSRespUsingPOST
    intent: Return the CN response to the GN for US scripts
    question: How do I send the Commercial Navigator response back for a US script?
  phrasing_ops: 1
  slug: nielseniq-cdargnicus-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARGNICUS ControllerApi
  name: NielsenIQ Cdargnicus Controllerapi API
  phrasing_intents:
  - id: postGnicUSRespUsingPOSTApi
    intent: Send a GNICUS response to the vendor
    question: How do I send a GNICUS response back to a vendor?
  phrasing_ops: 1
  slug: nielseniq-cdargnicus-controllerapi-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CDARVendorReports Controller
  name: NielsenIQ Cdarvendorreports Controller API
  phrasing_intents:
  - id: getAuditSummaryReportRespUsingGET
    intent: Get a vendor audit summary report
    question: How do I pull a vendor audit summary report for a client?
  phrasing_ops: 1
  slug: nielseniq-cdarvendorreports-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CIP GALAXY Controller
  name: NielsenIQ Cipgalaxy Controller API
  phrasing_intents:
  - id: getFunctionRespUsingGET
    intent: Read a CIP Galaxy function response
    question: How do I read the response from a CIP Galaxy function call?
  - id: putFunctionRespUsingPUT
    intent: Replace a CIP Galaxy function response
    question: How do I overwrite a CIP Galaxy function response?
  - id: postFunctionRespUsingPOST
    intent: Create a CIP Galaxy function response
    question: How do I create a new CIP Galaxy function response?
  - id: delFunctionRespUsingDELETE
    intent: Delete a CIP Galaxy function response
    question: How do I delete a CIP Galaxy function response?
  - id: patchFunctionRespUsingPATCH
    intent: Update a CIP Galaxy function response
    question: How do I partially update a CIP Galaxy function response?
  phrasing_ops: 5
  slug: nielseniq-cipgalaxy-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: CIP GALAXY FORM Controller
  name: NielsenIQ Cipgalaxyform Controller API
  phrasing_intents:
  - id: getFormFunctionRespUsingGET
    intent: Get a form function response
    question: How do I fetch the response from a CIP Galaxy form function?
  phrasing_ops: 1
  slug: nielseniq-cipgalaxyform-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: The Deployments API from NielsenIQ — 6 operation(s) for deployments.
  name: NielsenIQ Deployments API
  phrasing_intents:
  - id: 688cd23dbe4114127cd8747c
    intent: Chat with a deployment
    question: Can I send a chat message to an Azure OpenAI deployment and get a reply?
  - id: 688cd23dbe4114127cd8747d
    intent: Complete a prompt on a deployment
    question: Can I get a text completion for a prompt on a specific deployment?
  - id: 688cd23dbe4114127cd8747e
    intent: Embed text into vectors
    question: Can I turn a piece of text into a vector embedding for a machine learning model?
  - id: 688cd23dbe4114127cd87494
    intent: Generate images from a caption
    question: Can I generate images from a text caption on a DALL-E deployment?
  - id: 688cd23dbe4114127cd87495
    intent: Transcribe and translate audio
    question: Can I transcribe an audio file and translate it into English?
  - id: 688cd23dbe4114127cd87496
    intent: Transcribe audio into its language
    question: Can I transcribe an audio file into the language it was spoken in?
  phrasing_ops: 6
  slug: nielseniq-deployments-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: The Discoverdmevents API from NielsenIQ — 1 operation(s) for discoverdmevents.
  name: NielsenIQ Discoverdmevents API
  phrasing_intents:
  - id: postDISCOVERNotificationRespUsingPOST
    intent: Send a Discovery event notification
    question: How do I post a Discovery events notification to Nielseniq?
  phrasing_ops: 1
  slug: nielseniq-discoverdmevents-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: The Files API from NielsenIQ — 4 operation(s) for files.
  name: NielsenIQ Files API
  phrasing_intents:
  - id: 688cd23dbe4114127cd87483
    intent: List files in the Azure OpenAI resource
    question: What files are currently stored in my Azure OpenAI resource?
  - id: 688cd23dbe4114127cd87484
    intent: Upload a file from my machine
    question: How do I upload a local file to my Azure OpenAI resource?
  - id: 688cd23dbe4114127cd87485
    intent: Get details and status of a file
    question: How can I check the status of a specific file I uploaded?
  - id: 688cd23dbe4114127cd87486
    intent: Download the content of a file
    question: How do I download the contents of a file I uploaded?
  - id: 688cd23dbe4114127cd87487
    intent: Import a file from a URL
    question: Can I create a file by importing data from a URL?
  phrasing_ops: 5
  slug: nielseniq-files-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: The Fine Tuning API from NielsenIQ — 5 operation(s) for fine tuning.
  name: NielsenIQ Fine Tuning API
  phrasing_intents:
  - id: 688cd23dbe4114127cd87488
    intent: List fine-tuning jobs
    question: Which fine-tuning jobs have been run on my Azure OpenAI resource?
  - id: 688cd23dbe4114127cd87489
    intent: Get a fine-tuning job
    question: What is the status of one fine-tuning job?
  - id: 688cd23dbe4114127cd8748a
    intent: Delete a fine-tuning job
    question: How do I permanently delete a fine-tuning job?
  - id: 688cd23dbe4114127cd8748b
    intent: List events for a fine-tuning job
    question: What events have happened during a fine-tuning job?
  - id: 688cd23dbe4114127cd8748c
    intent: Cancel a fine-tuning job
    question: How do I stop a fine-tuning job that is still running?
  - id: 688cd23dbe4114127cd8748d
    intent: List checkpoints of a fine-tuning job
    question: Which checkpoints were saved during a fine-tuning job?
  phrasing_ops: 6
  slug: nielseniq-fine-tuning-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: The Jiraevents API from NielsenIQ — 1 operation(s) for jiraevents.
  name: NielsenIQ Jiraevents API
  phrasing_intents:
  - id: postJIRAUpdatesRespUsingPOST
    intent: Send Jira update events to Nielsen IQ
    question: How do I push Jira update events into Nielsen IQ?
  phrasing_ops: 1
  slug: nielseniq-jiraevents-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: The Models API from NielsenIQ — 2 operation(s) for models.
  name: NielsenIQ Models API
  phrasing_intents:
  - id: 688cd23dbe4114127cd8748e
    intent: List accessible Azure OpenAI models
    question: Which Azure OpenAI models can I use with my resource?
  - id: 688cd23dbe4114127cd8748f
    intent: Get an Azure OpenAI model's details
    question: What are the details of a specific Azure OpenAI model?
  phrasing_ops: 2
  slug: nielseniq-models-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: RDecoSystem Controller
  name: NielsenIQ Rdecosystem Controller API
  phrasing_intents:
  - id: getRdDispatchRespUsingGET
    intent: List dispatch records
    question: How do I list dispatch records for a provider?
  - id: getRdimageDispatchRespUsingGET
    intent: Get an image dispatch record
    question: How do I retrieve an image dispatch record by image ID?
  - id: rejectImageRespUsingPOST
    intent: Reject an image dispatch record
    question: How do I reject an image dispatch record?
  - id: getRdICVDispatchforNanKeyRespUsingGET
    intent: Get ICV dispatch records by nan key
    question: How do I list ICV dispatch records for a nan key?
  - id: getRdICVDispatchforExtrncodeRespUsingGET
    intent: Get ICV dispatch records by external code
    question: How do I list ICV dispatch records for an external code?
  - id: postackRdICVDispatchforIDRespUsingPOST
    intent: Acknowledge an ICV dispatch record by ID
    question: How do I acknowledge an ICV dispatch record by its ID?
  - id: postackRdICVDispatchRespUsingPOST
    intent: Acknowledge an ICV dispatch response
    question: How do I send an acknowledgement for an ICV dispatch response in the R&D ecosystem?
  - id: getRdICVDispatchRespUsingGET
    intent: List ICV dispatches awaiting ack
    question: Which ICV dispatches are waiting to be acknowledged?
  phrasing_ops: 9
  slug: nielseniq-rdecosystem-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: RDecoSystem BB Controller
  name: NielsenIQ Rdecosystembb Controller API
  phrasing_intents:
  - id: getRdFoundationalFeedRespUsingGET
    intent: List foundational feed records
    question: Which foundational feed records are available for a country?
  - id: updateBbProcessingStatusRespUsingPOST
    intent: Update a business block's processing status
    question: How do I mark a business block as processed or not?
  - id: resetBbProcessingStatusRespUsingPOST
    intent: Reset a BB processing status
    question: Can I reset a BB record's processing status to its initial state?
  - id: getRdimageDispatchRespUsingGET
    intent: Get an image dispatch record
    question: How do I look up an image dispatch record by image id?
  phrasing_ops: 4
  slug: nielseniq-rdecosystembb-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: Store Availability Bulk Controller
  name: NielsenIQ Storeavailabilitybulk Controller API
  phrasing_intents:
  - id: getBatchStoreAvailabilityRespUsingPOST
    intent: Check store availability for a batch of products
    question: Can I check whether a batch of products is in stock at stores near a location?
  - id: getAddCheckDigitRespUsingPOST
    intent: Add a check digit to a GTIN
    question: How do I validate a GTIN by checking its check digit?
  - id: getJobStatusRespUsingGET
    intent: Check the status of a store availability job
    question: Has my batch store availability job finished?
  phrasing_ops: 3
  slug: nielseniq-storeavailabilitybulk-controller-api
- baseURL: https://api.developer.nielseniq.com/data-access/v1
  baseurl_source: declared
  description: The Uploads API from NielsenIQ — 4 operation(s) for uploads.
  name: NielsenIQ Uploads API
  phrasing_intents:
  - id: 688cd23dbe4114127cd87490
    intent: Start an upload session
    question: How do I begin uploading a large file in parts?
  - id: 688cd23dbe4114127cd87491
    intent: Add a part to an upload
    question: How do I upload one segment of a large file?
  - id: 688cd23dbe4114127cd87492
    intent: Complete an upload
    question: How do I finalize an upload and get its result?
  - id: 688cd23dbe4114127cd87493
    intent: Cancel an upload
    question: Can I cancel an upload that's still in progress?
  phrasing_ops: 4
  slug: nielseniq-uploads-api
artifact_total: 84
common:
- group: other
  href: https://artifacts.apis.io/nielseniq/capabilities/nielseniq-capability-edges.yml
  title: NielsenIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/nielseniq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nielseniq/agentic-access/nielseniq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nielseniq-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nielseniq/rate-limits/nielseniq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nielseniq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nielseniq/plans/nielseniq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nielseniq-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nielseniq/rules/nielseniq-rules.yml
  title: ''
  type: Spectral
  url: rules/nielseniq-rules.yml
- group: design
  href: https://artifacts.apis.io/nielseniq/json-ld/nielseniq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nielseniq-context.jsonld
- group: design
  href: https://artifacts.apis.io/nielseniq/vocabulary/nielseniq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nielseniq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nielseniq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nielseniq/data-model/nielseniq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nielseniq-data-model.yml
- group: design
  href: https://artifacts.apis.io/nielseniq/conventions/nielseniq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nielseniq-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://nielseniq.com/global/en/legal/privacy-policy/
- group: design
  href: https://artifacts.apis.io/nielseniq/lifecycle/nielseniq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nielseniq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nielseniq/errors/nielseniq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nielseniq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nielseniq/conformance/nielseniq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nielseniq-conformance.yml
- group: other
  href: https://artifacts.apis.io/nielseniq/overlays/nielseniq-buy-data-access-catalogues-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nielseniq-buy-data-access-catalogues-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nielseniq/llms/nielseniq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nielseniq-llms.txt
- group: auth
  href: https://artifacts.apis.io/nielseniq/well-known/nielseniq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nielseniq-security.txt
- group: agent
  href: https://artifacts.apis.io/nielseniq/well-known/nielseniq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nielseniq-well-known.yml
- group: other
  href: https://artifacts.apis.io/nielseniq/hosts/nielseniq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nielseniq-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://nielseniq.com/global/en/insights/pricing-and-promotion/
- group: auth
  href: https://artifacts.apis.io/nielseniq/authentication/nielseniq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nielseniq-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nielseniq.com/global/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.developer.nielseniq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.developer.nielseniq.com/apis
- group: auth
  href: https://artifacts.apis.io/nielseniq/security/nielseniq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nielseniq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nielseniq/security/nielseniq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nielseniq-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://nielseniq.com/global/en/insights/
- group: company
  title: ''
  type: Newsroom
  url: https://nielseniq.com/global/en/news-center/
- group: operate
  title: ''
  type: Support
  url: https://nielseniq.com/global/en/about-us/contact-us/
- group: start
  title: ''
  type: Login
  url: https://nielseniq.com/global/en/about-us/login/
- group: company
  title: ''
  type: About
  url: https://nielseniq.com/global/en/about-us/
- group: other
  title: ''
  type: Leadership
  url: https://nielseniq.com/global/en/about-us/leadership/
- group: company
  title: ''
  type: Careers
  url: https://nielseniq.com/global/en/careers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.nielseniq.com/overview/default.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nielseniq.com/global/en/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nielseniq.com/global/en/legal/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nielseniq/
- group: other
  title: ''
  type: X
  url: https://www.x.com/nielseniq/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@NielsenIQGlobal/
- group: commercial
  href: https://artifacts.apis.io/nielseniq/terms/nielseniq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nielseniq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nielseniq/privacy/nielseniq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nielseniq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nielseniq/eligibility/nielseniq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nielseniq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nielseniq/data-license/nielseniq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nielseniq-data-license.yml
created: '2026-10-18'
description: NielsenIQ (NIQ) is a global consumer intelligence company that measures consumer purchasing and retail sales across markets, providing retail measurement, consumer panel, e-commerce, pricing and promotion, brand health and analytics solutions to consumer packaged goods manufacturers and retailers. Its website describes it as delivering "The Full View" of consumer intelligence; it is publicly listed, with investor relations at investors.nielseniq.com.
finops:
- has_sources: true
  method: derived
  name: NielsenIQ Finops
  primary_unit: ''
  service_category: ''
  slug: nielseniq-finops
  template: true
image: https://nielseniq.com/wp-content/uploads/sites/4/2023/03/meta-image-new-brand.png
json_schemas:
- name: AddCheckDigit
  property_count: 2
  slug: nielseniq-add-check-digit
- name: audioVerboseResponse
  property_count: 5
  slug: nielseniq-audio-verbose-response
- name: BarterRequestApi
  property_count: 0
  slug: nielseniq-barter-request-api
- name: BarterRequest
  property_count: 0
  slug: nielseniq-barter-request
- name: BarterRespApi
  property_count: 0
  slug: nielseniq-barter-resp-api
- name: BarterResp
  property_count: 0
  slug: nielseniq-barter-resp
- name: BatchStoreAvailabilityRequest
  property_count: 1
  slug: nielseniq-batch-store-availability-request
- name: BatchStoreAvailability
  property_count: 1
  slug: nielseniq-batch-store-availability
- name: CataloguesRequest
  property_count: 0
  slug: nielseniq-catalogues-request
- name: CataloguesResp
  property_count: 0
  slug: nielseniq-catalogues-resp
- name: contentFilterChoiceResults
  property_count: 8
  slug: nielseniq-content-filter-choice-results
- name: createChatCompletionRequest
  property_count: 18
  slug: nielseniq-create-chat-completion-request
- name: createChatCompletionResponse
  property_count: 8
  slug: nielseniq-create-chat-completion-response
- name: EcollectionRespApi
  property_count: 0
  slug: nielseniq-ecollection-resp-api
- name: EcollectionResp
  property_count: 0
  slug: nielseniq-ecollection-resp
- name: FunctionRequest
  property_count: 0
  slug: nielseniq-function-request
- name: FunctionResp
  property_count: 0
  slug: nielseniq-function-resp
- name: generateImagesResponse
  property_count: 2
  slug: nielseniq-generate-images-response
- name: getAuditSummaryReportResponse
  property_count: 0
  slug: nielseniq-get-audit-summary-report-response
- name: GettokenRequest
  property_count: 0
  slug: nielseniq-gettoken-request
- name: GettokenResp
  property_count: 0
  slug: nielseniq-gettoken-resp
- name: GettokenprodnaRequest
  property_count: 0
  slug: nielseniq-gettokenprodna-request
- name: GettokenprodnaResp
  property_count: 0
  slug: nielseniq-gettokenprodna-resp
- name: GnicRequestApi
  property_count: 0
  slug: nielseniq-gnic-request-api
- name: GnicRequest
  property_count: 0
  slug: nielseniq-gnic-request
- name: GnicRequestUS
  property_count: 0
  slug: nielseniq-gnic-request-us
- name: GnicRequestUSApi
  property_count: 0
  slug: nielseniq-gnic-request-usapi
- name: GnicRespApi
  property_count: 0
  slug: nielseniq-gnic-resp-api
- name: GnicResp
  property_count: 0
  slug: nielseniq-gnic-resp
- name: GnicRespUS
  property_count: 0
  slug: nielseniq-gnic-resp-us
- name: GnicRespUSApi
  property_count: 0
  slug: nielseniq-gnic-resp-usapi
- name: imageGenerationsRequest
  property_count: 7
  slug: nielseniq-image-generations-request
- name: JobStatus
  property_count: 6
  slug: nielseniq-job-status
- name: Content
  property_count: 1
  slug: nielseniq-post-create-product-request
- name: Content
  property_count: 1
  slug: nielseniq-rd-dispatch-resp
- name: Content
  property_count: 1
  slug: nielseniq-rd-foundational-feed-resp
- name: Content
  property_count: 1
  slug: nielseniq-rdecosystem-ack-rd-icvdispatch-response
- name: Content
  property_count: 3
  slug: nielseniq-rdecosystem-rd-icvdispatch-response
- name: RdecosystemRdimagedispatchGet200ImagePngResponse
  property_count: 0
  slug: nielseniq-rdecosystem-rdimagedispatch-get200-image-png-response
- name: RdecosystembbRdimagedispatchGet200ImagePngResponse
  property_count: 0
  slug: nielseniq-rdecosystembb-rdimagedispatch-get200-image-png-response
- name: Content
  property_count: 5
  slug: nielseniq-reject-image-request
- name: Content
  property_count: 1
  slug: nielseniq-reset-bb-processing-status-request
- name: Content
  property_count: 2
  slug: nielseniq-reset-bb-processing-status-resp
- name: Content
  property_count: 1
  slug: nielseniq-update-bb-processing-status-request
- name: Content
  property_count: 2
  slug: nielseniq-update-bb-processing-status-resp
jsonld:
- class_count: 91
  name: Nielseniq Context
  property_count: 186
  slug: nielseniq-context
layout: provider
modified: '2026-10-18'
name: NielsenIQ
nav: Providers
network: true
overview: 'NielsenIQ publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Batches API, Bdametadata Controller API, Cdarbarter Controller API, and 22 more. Tagged areas include Company, Consumer Intelligence, Market Research, Retail Measurement, and Data & Analytics.


  The NielsenIQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NielsenIQ''s developer surface includes pricing, authentication, documentation, engineering blog, support, YouTube channel, and 37 more developer resources.'
plans:
- name: NielsenIQ Plans Pricing
  plan_count: 21
  slug: nielseniq-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 21
  name: NielsenIQ Rate Limits
  slug: nielseniq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: NielsenIQ API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 2
  slug: nielseniq-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.67
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 39.0
    discoverability: 92.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nielseniq/nielseniq-2026-11-03T140221.png
security:
- kind: authentication
  name: NielsenIQ Authentication
  slug: nielseniq-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: NielsenIQ Domain Security
  slug: nielseniq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NielsenIQ Vulnerability Disclosure
  slug: nielseniq-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: nielseniq-bulk-store-availability-processing
  slug: nielseniq-bulk-store-availability-processing
  url: https://artifacts.apis.io/nielseniq/skills/nielseniq-bulk-store-availability-processing.md
- name: nielseniq-create-chat-completion
  slug: nielseniq-create-chat-completion
  url: https://artifacts.apis.io/nielseniq/skills/nielseniq-create-chat-completion.md
- name: nielseniq-data-access-catalogues
  slug: nielseniq-data-access-catalogues
  url: https://artifacts.apis.io/nielseniq/skills/nielseniq-data-access-catalogues.md
- name: nielseniq-rd-foundational-feed
  slug: nielseniq-rd-foundational-feed
  url: https://artifacts.apis.io/nielseniq/skills/nielseniq-rd-foundational-feed.md
- name: nielseniq-rd-icv-dispatch
  slug: nielseniq-rd-icv-dispatch
  url: https://artifacts.apis.io/nielseniq/skills/nielseniq-rd-icv-dispatch.md
slug: nielseniq
tags:
- Company
- Consumer Intelligence
- Market Research
- Retail Measurement
- Data & Analytics
- Consumer Packaged Goods
website: https://nielseniq.com/global/en/
---
