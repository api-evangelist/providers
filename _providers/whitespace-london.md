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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 0
  name: Whitespace Agentic Access
  operation_count: 121
  slug: whitespace-london-agentic-access
  summary_line: 121 operations · 72 acting
api_count: 1
apis:
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Activities API from Whitespace — 4 operation(s) for activities.
  name: Whitespace Activities API
  phrasing_intents:
  - id: getApiActivitiesByRiskID
    intent: List activity for one contract version
    question: What has happened to a specific version of a contract?
  - id: getApiActivitiesByRootIDFull
    intent: List the full activity history of a root risk
    question: What has happened across every contract under a root risk?
  - id: getApiActivitiesFilterHelp
    intent: Get help filtering activity
    question: How do I filter activity by type and date?
  - id: postApiActivitiesFilter
    intent: Filter activity by type and date
    question: Can I see all activity of one type within a date range?
  phrasing_ops: 4
  slug: whitespace-london-activities-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Attachments API from Whitespace — 7 operation(s) for attachments.
  name: Whitespace Attachments API
  phrasing_intents:
  - id: getApiAttachmentsByCorporateByLogo
    intent: Get a corporate logo
    question: How do I download the coloured or black-and-white logo of a broker or carrier?
  - id: getApiAttachmentsByRootID
    intent: Get metadata for all attachments on a risk
    question: What attachments are available on a risk, and what do they look like?
  - id: getApiAttachmentsArrayByRootID
    intent: Get attachment metadata as an array
    question: Can I get a risk's attachments returned as an array?
  - id: getApiAttachmentsByParentDocIDByIdentifier
    intent: Download an attachment
    question: How do I download a file attached to a risk?
  - id: postApiAttachmentsByRiskIDByAttachmentName
    intent: Upload an attachment to a risk
    question: How does a broker upload a document to a risk?
  - id: postApiAttachmentsByRootIDShowToCarriers
    intent: Show an attachment to carriers
    question: How does a broker make a risk attachment visible to carriers?
  - id: postApiAttachbyunderwriterByRiskIDByUnderwriterChannelByAttachmentname
    intent: Upload an attachment as an underwriter
    question: How does an underwriter attach a document to a contract?
  phrasing_ops: 7
  slug: whitespace-london-attachments-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Bind Notify Parties API from Whitespace — 1 operation(s) for bind notify parties.
  name: Whitespace Bind Notify Parties API
  phrasing_intents:
  - id: postApiBindNotifyParties
    intent: Bind notify and non-notify parties to a declaration
    question: How do I attach the parties who should be notified to a declaration?
  phrasing_ops: 1
  slug: whitespace-london-bind-notify-parties-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Comments API from Whitespace — 2 operation(s) for comments.
  name: Whitespace Comments API
  phrasing_intents:
  - id: getApiComments
    intent: List all comments (deprecated)
    question: How do I get every comment a user can see, the old way?
  - id: postApiComments
    intent: Comment on a broker-carrier discussion
    question: How does a broker start a discussion with the carrier team on a risk?
  - id: getApiCommentsGlobal
    intent: List global platform comments
    question: What global messages has Whitespace sent to all platform users?
  phrasing_ops: 3
  slug: whitespace-london-comments-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Customer API from Whitespace — 2 operation(s) for customer.
  name: Whitespace Customer API
  phrasing_intents:
  - id: getApiCustomerByTeamIDByUniqueID
    intent: Get a customer's additional data
    question: How do I read the extra data stored on a customer record?
  - id: postApiCustomerByTeamIDByUniqueIDByKey
    intent: Save external reference data on a customer
    question: How do I store a reference to a customer's record in another system?
  - id: deleteApiCustomerByTeamIDByUniqueIDByKey
    intent: Delete additional data on a customer
    question: How do I remove one stored data key from a customer?
  phrasing_ops: 3
  slug: whitespace-london-customer-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Data API from Whitespace — 6 operation(s) for data.
  name: Whitespace Data API
  phrasing_intents:
  - id: getApiV2204DataByRiskID
    intent: Read old v22.04 data for a risk
    question: How do I read the v22.04 defined data for a risk?
  - id: postApiV2204DataByRiskID
    intent: Set old v22.04 data on a risk
    question: How do I set v22.04 data on a risk with the old endpoint?
  - id: getApiV2204DataByRiskIDTagsetByTagset
    intent: Read old v22.04 data for a risk with a tagset
    question: How do I read v22.04 data for a risk using the ACORDGPM tagset?
  - id: postApiV2204DataByRiskIDVerify
    intent: Verify old v22.04 data for a risk
    question: How do I check old v22.04 data for a risk before saving it?
  - id: getApiV2309DataByRiskID
    intent: Read v23.09 data for a risk
    question: How do I read the v23.09 tagged data for a risk?
  - id: postApiV2309DataByRiskID
    intent: Set v23.09 data on a risk
    question: How do I set v23.09 data on a risk with the new endpoint?
  - id: getApiV2309DataByRiskIDTagsetByTagset
    intent: Read v23.09 data for a risk with a tagset
    question: How do I read v23.09 data for a risk using the ACORDGPM tagset?
  - id: postApiV2309DataByRiskIDVerify
    intent: Verify v23.09 data for a risk
    question: How do I check v23.09 data for a risk before saving it?
  phrasing_ops: 8
  slug: whitespace-london-data-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Documents API from Whitespace — 4 operation(s) for documents.
  name: Whitespace Documents API
  phrasing_intents:
  - id: getApiDocumentsByDocID
    intent: Read a risk or shared document
    question: How do I read a risk document by its ID?
  - id: getApiDocumentsCorporateApprovedCarriersGetAll
    intent: List approved carriers
    question: Which carriers are on the approved list?
  - id: postApiDocumentsCorporateApprovedCarriersSaveAndPropagate
    intent: Set the broker's approved carrier list
    question: How do I set which carriers brokers can show risks to?
  - id: getApiDocumentsGetLineGuidanceForRootByRootID
    intent: Get line guidance for a risk
    question: What line guidance should I show for a risk?
  phrasing_ops: 4
  slug: whitespace-london-documents-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Endorsements API from Whitespace — 1 operation(s) for endorsements.
  name: Whitespace Endorsements API
  phrasing_intents:
  - id: getApiEndorsementsByRootID
    intent: List endorsements for a risk
    question: Which endorsements have been given to a particular risk?
  phrasing_ops: 1
  slug: whitespace-london-endorsements-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Export API from Whitespace — 1 operation(s) for export.
  name: Whitespace Export API
  phrasing_intents:
  - id: postExportPdfByRiskID
    intent: Export a risk contract as a PDF
    question: How do I download the contract for a risk as a PDF?
  phrasing_ops: 1
  slug: whitespace-london-export-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Internal Broker Note API from Whitespace — 1 operation(s) for internal broker note.
  name: Whitespace Internal Broker Note API
  phrasing_intents:
  - id: postApiBrokerNoteByRootIDSave
    intent: Add text to a risk's broker note
    question: How do I add a note to the broker's internal notes on a risk?
  phrasing_ops: 1
  slug: whitespace-london-internal-broker-note-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Labels API from Whitespace — 3 operation(s) for labels.
  name: Whitespace Labels API
  phrasing_intents:
  - id: deleteApiLabelsByRootOrLabelID
    intent: Remove a label from a risk
    question: How do I remove a label from a risk?
  - id: getApiLabelsByRootOrLabelID
    intent: Get labels applied to a risk
    question: Which labels have been applied to a particular risk?
  - id: postApiLabelsByRootOrLabelID
    intent: Add a label to a risk
    question: How do I tag a risk with a label?
  - id: getApiLabelsSuggested
    intent: List frequently used labels
    question: What labels do people use most often when tagging risks?
  - id: getApiLabelsTeamLabels
    intent: List all labels on the team's risks
    question: Which labels have been applied across all risks in my team?
  phrasing_ops: 5
  slug: whitespace-london-labels-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Lines API from Whitespace — 1 operation(s) for lines.
  name: Whitespace Lines API
  phrasing_intents:
  - id: getApiLinesByRootIDCombinedSets
    intent: Get written and signed line documents for a risk
    question: Can I get both the written and signed versions of a risk's line documents?
  phrasing_ops: 1
  slug: whitespace-london-lines-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Lookup API from Whitespace — 6 operation(s) for lookup.
  name: Whitespace Lookup API
  phrasing_intents:
  - id: getApiLookupCheckByHeading
    intent: Check whether a heading maps to an MRC heading
    question: Does the heading Company map to an MRC heading?
  - id: getApiLookupHeadings
    intent: List all MRC headings
    question: What MRC headings are available for line items?
  - id: getApiLookupEndorsementHeadingsInSectionBySection
    intent: List endorsement section headings
    question: Which headings belong to the ContractChanges endorsement section?
  - id: getApiLookupHeadingsInSectionBySection
    intent: List section headings
    question: Which headings are in the RiskDetails section?
  - id: getApiLookupNamevariations
    intent: List MRC heading name variations
    question: What name variations exist for MRC headings?
  - id: getApiLookupPersonByEmail
    intent: Look up a person by email
    question: Can I find a person's data from their email address?
  phrasing_ops: 6
  slug: whitespace-london-lookup-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The MIReport API from Whitespace — 2 operation(s) for mireport.
  name: Whitespace MI Report API
  phrasing_intents:
  - id: postMireportFetch
    intent: Fetch the MI report data
    question: How do I download the prepared MI report after the data is refreshed?
  - id: postMireportPrepare
    intent: Refresh the MI report data
    question: How do I make sure the MI report is up to date before fetching it?
  phrasing_ops: 2
  slug: whitespace-london-mireport-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Overview API from Whitespace — 1 operation(s) for overview.
  name: Whitespace Overview API
  phrasing_intents:
  - id: getApiOverviewByRootID
    intent: Get background documents for a risk
    question: What documents are available to background a risk?
  phrasing_ops: 1
  slug: whitespace-london-overview-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Owner API from Whitespace — 1 operation(s) for owner.
  name: Whitespace Owner API
  phrasing_intents:
  - id: getApiOwnerByRootID
    intent: Get the owner of a risk
    question: Who owns a particular risk on the platform?
  - id: postApiOwnerByRootID
    intent: Assign ownership of a risk
    question: How do I assign a user as the owner of a risk?
  phrasing_ops: 2
  slug: whitespace-london-owner-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Questionnaire API from Whitespace — 3 operation(s) for questionnaire.
  name: Whitespace Questionnaire API
  phrasing_intents:
  - id: getApiV2309DataQuestionnaireByRiskID
    intent: List only answered questions on a risk
    question: Which questions on a risk have already been answered?
  - id: getApiQuestionnaireByRiskID
    intent: List all questions on a risk
    question: What questions are on a risk's questionnaire, including unanswered ones?
  - id: postApiQuestionnaireByRiskIDAnswer
    intent: Answer a risk's questionnaire questions
    question: How do I answer the questions on a risk's questionnaire in one call?
  phrasing_ops: 3
  slug: whitespace-london-questionnaire-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Risks API from Whitespace — 55 operation(s) for risks.
  name: Whitespace Risks API
  phrasing_intents:
  - id: getApiRisksByRiskID
    intent: Get a risk in JMRC format
    question: How do I fetch a risk's full policy text in JMRC format?
  - id: postApiRisksByRiskIDEditLineItem
    intent: Edit one line item on a risk
    question: How do I change a single line item on a risk without resending the whole policy?
  - id: postApiRisksByRiskIDEditMultipleLineItems
    intent: Edit several line items on a risk
    question: How do I update many line items on a risk in one call?
  - id: postApiRisksByRiskIDChangeDraftNowQuoteInPreparation
    intent: Mark a draft as a quote in preparation
    question: How does an underwriter mark a draft as a quote in preparation?
  - id: postApiRisksByRiskIDCloneDraft
    intent: Clone a draft risk as a new draft
    question: How do I clone a draft risk as a new draft for a different insured?
  - id: postApiRisksByRiskIDDeclineQuoteRequest
    intent: Decline a quote request
    question: How does an underwriter decline a quote request?
  - id: postApiRisksByRiskIDDraftToFirmOrder
    intent: Convert a draft risk to a firm order
    question: How does a broker convert a draft risk into a firm order?
  - id: getApiRisksByRiskIDEndorsementFollowers
    intent: List follower carriers on an endorsement
    question: Which carriers are following an endorsement?
  phrasing_ops: 55
  slug: whitespace-london-risks-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Sections API from Whitespace — 1 operation(s) for sections.
  name: Whitespace Sections API
  phrasing_intents:
  - id: postApiSectionsByRootIDSave
    intent: Save sections for a risk
    question: How does a broker mark which sections apply to a risk?
  phrasing_ops: 1
  slug: whitespace-london-sections-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Shared API from Whitespace — 3 operation(s) for shared.
  name: Whitespace Shared API
  phrasing_intents:
  - id: getApiSharedCorporate
    intent: List all companies on the platform
    question: Which companies operate on the Whitespace Platform?
  - id: getApiSharedCompressedCorporate
    intent: Download compressed corporate data
    question: Can I get the full corporate list compressed?
  - id: getApiSharedCorporateMemberStates
    intent: List member state values
    question: What states can a company member be in?
  phrasing_ops: 3
  slug: whitespace-london-shared-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Show Declaration to Facility API from Whitespace — 2 operation(s) for show declaration to facility.
  name: Whitespace Show Declaration to Facility API
  phrasing_intents:
  - id: postApiDeclarationsByRiskIDShowToFacilityByFacilityID
    intent: Show a firm order to a facility
    question: How do I send a bindable quote to a facility?
  - id: postApiShowDeclarationToFacility
    intent: Show a declaration to a facility (legacy)
    question: Is there an older endpoint for showing a declaration to a facility?
  phrasing_ops: 2
  slug: whitespace-london-show-declaration-to-facility-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The Summary API from Whitespace — 2 operation(s) for summary.
  name: Whitespace Summary API
  phrasing_intents:
  - id: getApiSummary
    intent: List risk summaries
    question: How do I page through risk summaries?
  - id: postApiSummary
    intent: Search risk summaries with filters
    question: Can I filter risk summaries by status?
  - id: getApiSummaryPinned
    intent: List pinned risk summaries
    question: Which risks are pinned?
  phrasing_ops: 3
  slug: whitespace-london-summary-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  description: The User API from Whitespace — 3 operation(s) for user.
  name: Whitespace User API
  phrasing_intents:
  - id: getApiUserColleagues
    intent: List my colleagues
    question: Who are the colleagues on my Corporate account?
  - id: getApiUserColleaguesByState
    intent: List colleagues in a state
    question: Which colleagues are live or suspended?
  - id: getApiUserMyDetails
    intent: Get my user details
    question: What information is stored about the logged-in user?
  phrasing_ops: 3
  slug: whitespace-london-user-api
- baseURL: https://sandbox.whitespace.co.uk/
  baseurl_source: declared
  conformant_ops: 1
  description: The Version API from Whitespace — 1 operation(s) for version.
  name: Whitespace Version API
  phrasing_intents:
  - id: getApiVersion
    intent: Get the latest API library build version
    question: Which build of the Whitespace API library is the latest?
  phrasing_ops: 1
  slug: whitespace-london-version-api
artifact_total: 35
asyncapis:
- description: An AsyncAPI description of the Whitespace Platform event surface, generated by API Evangelist from Whitespace's own published queue guides. Whitespace does NOT publish an AsyncAPI document and does no
  name: Whitespace Platform Activity Queues
  slug: whitespace-london-queues-asyncapi
collections:
- collection_type: open
  name: Whitespace Platform API
  slug: open-whitespace-london-platform
common:
- group: other
  href: https://artifacts.apis.io/whitespace-london/capabilities/whitespace-london-capability-edges.yml
  title: Whitespace Business Capability Map
  type: CapabilityMap
  url: capabilities/whitespace-london-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whitespace-london/agentic-access/whitespace-london-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whitespace-london-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whitespace-london/security/whitespace-london-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whitespace-london-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whitespace-london/authentication/whitespace-london-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whitespace-london-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.whitespace.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.whitespace.co.uk/
- group: docs
  title: ''
  type: APIReference
  url: https://swagger.whitespace.co.uk/
- group: build
  title: ''
  type: Integration
  url: https://www.whitespace.co.uk/integration/
- group: operate
  title: ''
  type: Support
  url: https://www.whitespace.co.uk/support-training/
- group: company
  title: ''
  type: Blog
  url: https://www.whitespace.co.uk/news-events/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.whitespace.co.uk/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.whitespace.co.uk/interchange-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whitespace.co.uk/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whitespace-software-limited
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/WhitespaceEC1
- group: other
  title: ''
  type: ParentCompany
  url: https://www.verisk.com
- group: build
  href: https://artifacts.apis.io/whitespace-london/packages/whitespace-london-packages.yml
  title: ''
  type: Packages
  url: packages/whitespace-london-packages.yml
- group: build
  href: https://artifacts.apis.io/whitespace-london/cli/whitespace-london-cli.yml
  title: ''
  type: CLI
  url: cli/whitespace-london-cli.yml
- group: design
  href: https://artifacts.apis.io/whitespace-london/conventions/whitespace-london-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whitespace-london-conventions.yml
- group: design
  href: https://artifacts.apis.io/whitespace-london/errors/whitespace-london-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whitespace-london-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whitespace-london/lifecycle/whitespace-london-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whitespace-london-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.whitespace.co.uk/How_does_API_versioning_work.pdf
- group: operate
  href: https://artifacts.apis.io/whitespace-london/changelog/whitespace-london-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/whitespace-london-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.whitespace.co.uk/release-notes
- group: start
  href: https://artifacts.apis.io/whitespace-london/sandbox/whitespace-london-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/whitespace-london-sandbox.yml
- group: design
  href: https://artifacts.apis.io/whitespace-london/conformance/whitespace-london-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whitespace-london-conformance.yml
- group: design
  href: https://artifacts.apis.io/whitespace-london/data-model/whitespace-london-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whitespace-london-data-model.yml
- group: docs
  href: https://artifacts.apis.io/whitespace-london/asyncapi/whitespace-london-queues-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/whitespace-london-queues-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/whitespace-london/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/whitespace-london/mcp/whitespace-london-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/whitespace-london-mcp.yml
- group: agent
  href: https://artifacts.apis.io/whitespace-london/llms/whitespace-london-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whitespace-london-llms.txt
- group: other
  href: https://artifacts.apis.io/whitespace-london/overlays/whitespace-london-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whitespace-london-platform-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.whitespace.co.uk/
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.whitespace.co.uk/Getting_Started_with_the_Whitespace_API.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whitespace-software
- group: start
  title: ''
  type: Login
  url: https://www.whitespaceplatform.com/
- group: other
  href: https://artifacts.apis.io/whitespace-london/privacy/whitespace-london-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whitespace-london-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/whitespace-london/deprecation/whitespace-london-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/whitespace-london-deprecation-policy.yml
created: '2026-07-25'
description: 'Whitespace Software Limited is a London-based digital placing platform for the Lloyd''s and London (re)insurance market, and one of only two electronic placing systems given fully recognised status by Lloyd''s. Acquired by Verisk (via Sequel), Whitespace lets brokers and underwriters create, negotiate, quote, firm-order, line, sign and endorse fully digital subscription-market contracts in place of the traditional slip, across property and casualty, specialty, marine, aviation, energy and reinsurance business written in the United Kingdom and internationally. Its API posture is unusually strong for the insurance sector but only half open: the reference documentation is genuinely public and unauthenticated at apidocs.whitespace.co.uk, with a complete OpenAPI 3.0.0 description of 113 endpoints served through Swagger UI at swagger.whitespace.co.uk, yet there is no self-serve signup. Sandbox and production service tokens are issued by Whitespace Support to contracted broker, carrier
  and vendor organisations, are IP-allowlisted and expire within a year, so the integration surface itself is partner-gated. Whitespace is ACORD-native rather than merely ACORD-aware: it authored the JSON Market Reform Contract (JMRC) standard and donated it to ACORD for incorporation into the Global Reinsurance and Large Commercial data standards, and its Defined Data API returns contract values tagged with an ACORDGPM tagset alongside MRC headings. Event integration is delivered as per-client Azure Service Bus queues rather than webhooks, and no AsyncAPI, GraphQL or public Postman workspace is published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Whitespace
nav: Providers
network: true
overview: 'Whitespace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Activities API, Attachments API, Bind Notify Parties API, and 21 more. Tagged areas include Insurance, United Kingdom, Reinsurance, Property and Casualty, and Insurtech.


  The Whitespace catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Whitespace''s developer surface includes authentication, documentation, API reference, support, engineering blog, CLI, changelog, and 31 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Whitespace API Rules
  rule_count: 58
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 12
  slug: whitespace-london-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.4
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 53.3
    developer_ergonomics: 73.8
    discoverability: 66.1
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whitespace-london/whitespace-london-2026-08-17T082915.png
security:
- kind: authentication
  name: Whitespace Authentication
  slug: whitespace-london-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Whitespace Domain Security
  slug: whitespace-london-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 5
skills:
- name: Place and sign a London-market risk as a broker
  slug: whitespace-london-broker-place-and-sign
  url: https://artifacts.apis.io/whitespace-london/skills/whitespace-london-broker-place-and-sign.md
- name: Extract and write contract data with the Defined Data API (ACORD tagset)
  slug: whitespace-london-defined-data-acord
  url: https://artifacts.apis.io/whitespace-london/skills/whitespace-london-defined-data-acord.md
- name: Run the endorsement lifecycle on a bound contract
  slug: whitespace-london-endorsement-lifecycle
  url: https://artifacts.apis.io/whitespace-london/skills/whitespace-london-endorsement-lifecycle.md
- name: Build a queue-driven Whitespace integration
  slug: whitespace-london-queue-driven-integration
  url: https://artifacts.apis.io/whitespace-london/skills/whitespace-london-queue-driven-integration.md
- name: Quote a risk and write a line as an underwriter
  slug: whitespace-london-underwriter-quote-and-write-line
  url: https://artifacts.apis.io/whitespace-london/skills/whitespace-london-underwriter-quote-and-write-line.md
slug: whitespace-london
tags:
- Insurance
- United Kingdom
- Reinsurance
- Property and Casualty
- Insurtech
- Brokerage
- Underwriting
- Placing Platform
- London Market
- Lloyd's of London
- ACORD
- Market Infrastructure
- Real-Time
website: https://www.whitespace.co.uk/
---
