---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: HM Land Registry Agentic Access
  operation_count: 29
  slug: hm-land-registry-agentic-access
  summary_line: 29 operations · 11 acting
api_count: 11
apis:
- baseURL: https://businessgateway.landregistry.gov.uk/bg2/api
  baseurl_source: declared
  description: B2B API for conveyancers to submit applications, retrieve official copies, and run priority searches. Documentation and OpenAPI contracts are provided.
  name: HM Land Registry Business Gateway API
  phrasing_intents:
  - id: ApplicationInformationAPI
    intent: Get v0 application information
    question: What is the status of my v0 application?
  - id: get_application_information_v1
    intent: Get v1 application information
    question: What does the v1 application information endpoint return?
  phrasing_ops: 2
  slug: hm-land-registry-business-gateway-api
- description: Live SPARQL 1.1 query endpoint over HM Land Registry's open linked data — Price Paid Data transaction records for every property sale in England and Wales lodged for registration, and the UK House Pri
  name: HM Land Registry Open Data SPARQL API
  slug: hm-land-registry-open-data-sparql-api
- description: W3C Linked Data API over the Price Paid Data dataset, exposing every property sale in England and Wales sold for value and lodged for registration since 1995. Resources resolve at /data/ppi/ with cont
  name: HM Land Registry Price Paid Data Linked Data API
  slug: hm-land-registry-price-paid-linked-data-api
- description: W3C Linked Data API over the UK House Price Index, the official house price statistic calculated by the Office for National Statistics from HM Land Registry, Registers of Scotland and Land and Propert
  name: UK House Price Index Linked Data API
  slug: uk-house-price-index-linked-data-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The Application information API API from HM Land Registry — 2 operation(s) for application information api.
  name: HM Land Registry Application information API
  phrasing_intents:
  - id: ApplicationInformationAPI
    intent: Get v0 application information
    question: What is the status of my v0 application?
  - id: get_application_information_v1
    intent: Get v1 application information
    question: What does the v1 application information endpoint return?
  phrasing_ops: 2
  slug: hm-land-registry-application-information-api-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The Attach a document API from HM Land Registry — 1 operation(s) for attach a document.
  name: HM Land Registry Attach a document API
  phrasing_intents:
  - id: attach_a_document_v1
    intent: Attach a document to a land registry application
    question: How do I attach a scanned deed to an existing land registry application?
  phrasing_ops: 1
  slug: hm-land-registry-attach-a-document-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The Attach a message API from HM Land Registry — 1 operation(s) for attach a message.
  name: HM Land Registry Attach a message API
  phrasing_intents:
  - id: attach_a_message_v1
    intent: Attach a message to a land registry application
    question: How do I add a note to an existing application request?
  phrasing_ops: 1
  slug: hm-land-registry-attach-a-message-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: Dataset discovery, metadata and download URL minting.
  name: HM Land Registry Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List the land and property datasets
    question: Which datasets are available for bulk download?
  - id: getDataset
    intent: Get a dataset's metadata and resources
    question: What does a particular dataset contain?
  - id: getDatasetFileDownloadUrl
    intent: Download a file from a dataset
    question: How do I download a specific file from a dataset?
  - id: getDatasetHistory
    intent: List a dataset's historical files
    question: Which historical files have been published for a dataset?
  phrasing_ops: 4
  slug: hm-land-registry-datasets-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The Download a document API API from HM Land Registry — 2 operation(s) for download a document api.
  name: HM Land Registry Download a document API
  phrasing_intents:
  - id: download_a_document_v1
    intent: Get a download link for a Land Registry document
    question: How do I get a download link for a Land Registry correspondence or completion document?
  - id: DownloadADocument
    intent: Download a Land Registry document
    question: How do I download the actual contents of a Land Registry document?
  phrasing_ops: 2
  slug: hm-land-registry-download-a-document-api-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The draft-titles API from HM Land Registry — 1 operation(s) for draft-titles.
  name: HM Land Registry Draft Titles API
  phrasing_intents:
  - id: getDraftTitle
    intent: Get a draft title's summary
    question: What summary information is held for a draft title?
  phrasing_ops: 1
  slug: hm-land-registry-draft-titles-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The ECD API from HM Land Registry — 1 operation(s) for ecd.
  name: HM Land Registry ECD API
  phrasing_intents:
  - id: getEstimateCompletionDate
    intent: Estimate when a land registry application completes
    question: When is my land registry application expected to complete?
  phrasing_ops: 1
  slug: hm-land-registry-ecd-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The Notifications API API from HM Land Registry — 4 operation(s) for notifications api.
  name: HM Land Registry Notifications API
  phrasing_intents:
  - id: ReceiveNotificationsAPI
    intent: List unacknowledged notifications
    question: What notifications have been sent to my account that I haven't acknowledged yet?
  - id: AcknowledgeNotificationsAPI
    intent: Acknowledge notifications
    question: How do I mark notifications as processed so they stop showing up?
  - id: get_notifications_v1
    intent: List unacknowledged notifications (v1)
    question: Can I list notifications using the v1 notifications endpoint?
  - id: acknowledge_notifications_v1
    intent: Acknowledge notifications (v1)
    question: How do I acknowledge notifications with the v1 endpoint?
  phrasing_ops: 4
  slug: hm-land-registry-notifications-api-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The Official Search of Whole with Data API from HM Land Registry — 1 operation(s) for official search of whole with data.
  name: HM Land Registry Official Search of Whole with Data API
  phrasing_intents:
  - id: submitOfficialSearchOfWholeWithPriority
    intent: Apply for an Official Search of Whole with priority
    question: Can a purchaser apply for an Official Search of Whole with priority?
  phrasing_ops: 1
  slug: hm-land-registry-official-search-of-whole-with-data-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: Proprietor information related to a title.
  name: HM Land Registry Registered Proprietor Names API
  phrasing_intents:
  - id: getRegisteredProprietorNames
    intent: List registered proprietor names for a title
    question: Who is registered as the owner of a property by its title number?
  phrasing_ops: 1
  slug: hm-land-registry-registered-proprietor-names-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The Send a document API API from HM Land Registry — 3 operation(s) for send a document api.
  name: HM Land Registry Send a document API
  phrasing_intents:
  - id: CreateAnUploadURL
    intent: Get a URL to upload a document (v0)
    question: How do I get a URL to upload a document for a land registry application?
  - id: UploadADocument
    intent: Upload a document to an application
    question: How do I upload the actual file contents once I have an upload URL?
  - id: send_a_document_v1
    intent: Request an upload URL for application attachments (v1)
    question: Can I request an upload URL for my application attachments with the v1 endpoint?
  phrasing_ops: 3
  slug: hm-land-registry-send-a-document-api-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: The Submit an application API API from HM Land Registry — 2 operation(s) for submit an application api.
  name: HM Land Registry Submit an application API
  phrasing_intents:
  - id: SubmitAnApplicationAPI
    intent: Submit a land registry application (v0)
    question: How do I submit a land registry application using the v0 API?
  - id: submit_an_application_to_change_the_register_v1
    intent: Submit a land registry application (v1)
    question: How do I submit a land registry application using the v1 API?
  phrasing_ops: 2
  slug: hm-land-registry-submit-an-application-api-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: Operations relating to titles for land or property.
  name: HM Land Registry Title API
  phrasing_intents:
  - id: getTitle
    intent: Get summary information for a title
    question: What is the summary of a registered title?
  phrasing_ops: 1
  slug: hm-land-registry-title-api
- baseURL: https://landregistry.data.gov.uk/landregistry/query
  baseurl_source: declared
  description: Operations regarding titles
  name: HM Land Registry Titles API
  phrasing_intents:
  - id: getOfficialCopiesAvailability
    intent: Check availability of official copies for a title
    question: Are the title register and title plan available for a title number?
  phrasing_ops: 1
  slug: hm-land-registry-titles-api
artifact_total: 77
asyncapis:
- description: Event surface of the HM Land Registry Business Gateway. As an application to change the Land Register moves through HMLR processing, HMLR raises notifications about it. Business units retrieve their n
  name: HM Land Registry Business Gateway Notifications
  slug: hm-land-registry-business-gateway-notifications-asyncapi
collections:
- collection_type: open
  name: Land Register API
  slug: open-hm-land-registry-land-register-api
- collection_type: open
  name: HMLR Business Gateway
  slug: open-hm-land-registry-official-copy-document-availability-v1-customer-test
- collection_type: open
  name: Official Copy Document Availability Service
  slug: open-hm-land-registry-official-copy-document-availability-v1
- collection_type: open
  name: HMLR Business Gateway
  slug: open-hm-land-registry-official-copy-document-availability-v2-customer-test
- collection_type: open
  name: Official Copy Document Availability Service
  slug: open-hm-land-registry-official-copy-document-availability-v2
- collection_type: open
  name: Official Search of Whole with Data
  slug: open-hm-land-registry-official-search-of-whole-with-data
- collection_type: open
  name: Registered Proprietor Names Service
  slug: open-hm-land-registry-registered-proprietor-names
- collection_type: open
  name: V0.3 'Submit an application to change the Land Register API' Schema
  slug: open-hm-land-registry-submit-application-to-change-the-register-v0
- collection_type: open
  name: V1.0 'Submit an application to change the Land Register API' Schema
  slug: open-hm-land-registry-submit-application-to-change-the-register-v1
- collection_type: open
  name: Use Land and Property Data API
  slug: open-hm-land-registry-use-land-property-data
common:
- group: design
  href: https://artifacts.apis.io/hm-land-registry/rules/hm-land-registry-rules.yml
  title: ''
  type: Spectral
  url: rules/hm-land-registry-rules.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/json-ld/hm-land-registry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hm-land-registry-context.jsonld
- group: design
  href: https://artifacts.apis.io/hm-land-registry/vocabulary/hm-land-registry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hm-land-registry-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/hm-land-registry/asyncapi/hm-land-registry-business-gateway-notifications-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/hm-land-registry-business-gateway-notifications-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/hm-land-registry/lifecycle/hm-land-registry-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hm-land-registry-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/hm-land-registry/hosts/hm-land-registry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hm-land-registry-hosts.yml
- group: build
  href: https://artifacts.apis.io/hm-land-registry/integrations/hm-land-registry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hm-land-registry-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hm-land-registry/vendors/hm-land-registry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hm-land-registry-vendors.yml
- group: build
  href: https://artifacts.apis.io/hm-land-registry/packages/hm-land-registry-packages.yml
  title: ''
  type: SDKs
  url: packages/hm-land-registry-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gov.uk/world/mongolia/news
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hm-land-registry/overview
- group: company
  title: ''
  type: Blog
  url: https://www.gov.uk/search/news-and-communications
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gov.uk/search/news-and-communications.atom
- group: other
  href: https://artifacts.apis.io/hm-land-registry/overlays/hm-land-registry-land-register-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hm-land-registry-land-register-api-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/LandRegistry/bgtechdoc/issues
- group: agent
  href: https://artifacts.apis.io/hm-land-registry/agentic-access/hm-land-registry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hm-land-registry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hm-land-registry/security/hm-land-registry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hm-land-registry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hm-land-registry/security/hm-land-registry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hm-land-registry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hm-land-registry/authentication/hm-land-registry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hm-land-registry-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gov.uk/government/organisations/land-registry
- group: docs
  title: ''
  type: Documentation
  url: https://landregistry.github.io/bgtechdoc/
- group: docs
  title: ''
  type: Documentation
  url: https://use-land-property-data.service.gov.uk/api-information
- group: docs
  title: ''
  type: APIReference
  url: https://use-land-property-data.service.gov.uk/api-documentation
- group: auth
  title: ''
  type: Authentication
  url: https://landregistry.github.io/bgtechdoc/rest/get_started/developer_guide/index.html
- group: other
  title: ''
  type: OpenData
  url: https://landregistry.data.gov.uk/
- group: other
  title: ''
  type: OpenData
  url: https://www.gov.uk/land-registry-public-data
- group: other
  title: ''
  type: BulkData
  url: https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads
- group: commercial
  title: ''
  type: TermsOfService
  url: https://use-land-property-data.service.gov.uk/service-terms-of-use
- group: commercial
  title: ''
  type: License
  url: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- group: start
  title: ''
  type: SignUp
  url: https://use-land-property-data.service.gov.uk/registration
- group: start
  title: ''
  type: Onboarding
  url: https://www.gov.uk/guidance/direct-integration-with-business-gateway
- group: start
  title: ''
  type: Onboarding
  url: https://www.gov.uk/guidance/hm-land-registry-business-gateway
- group: other
  title: ''
  type: DeveloperPack
  url: https://www.gov.uk/guidance/business-gateway-developer-pack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LandRegistry
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/LandRegistry/bgtechdoc
- group: other
  title: ''
  type: Glossary
  url: https://landregistry.github.io/bgtechdoc/support/glossary/
- group: operate
  title: ''
  type: Support
  url: https://use-land-property-data.service.gov.uk/contact
- group: other
  title: ''
  type: Accessibility
  url: https://use-land-property-data.service.gov.uk/accessibility-statement
- group: build
  href: https://artifacts.apis.io/hm-land-registry/packages/hm-land-registry-packages.yml
  title: ''
  type: Packages
  url: packages/hm-land-registry-packages.yml
- group: agent
  href: https://artifacts.apis.io/hm-land-registry/well-known/hm-land-registry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hm-land-registry-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hm-land-registry/well-known/hm-land-registry-gov-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hm-land-registry-gov-uk-security.txt
- group: auth
  href: https://artifacts.apis.io/hm-land-registry/well-known/hm-land-registry-use-land-property-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hm-land-registry-use-land-property-data-security.txt
- group: agent
  href: https://artifacts.apis.io/hm-land-registry/mcp/hm-land-registry-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hm-land-registry-mcp.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/conformance/hm-land-registry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hm-land-registry-conformance.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/errors/hm-land-registry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hm-land-registry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/lifecycle/hm-land-registry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hm-land-registry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/conventions/hm-land-registry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hm-land-registry-conventions.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/conventions/hm-land-registry-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hm-land-registry-conventions.yml
- group: start
  href: https://artifacts.apis.io/hm-land-registry/sandbox/hm-land-registry-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hm-land-registry-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/hm-land-registry/changelog/hm-land-registry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hm-land-registry-changelog.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/components/hm-land-registry-components.yml
  title: ''
  type: Components
  url: components/hm-land-registry-components.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/data-model/hm-land-registry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hm-land-registry-data-model.yml
- group: design
  href: https://artifacts.apis.io/hm-land-registry/vocabulary/hm-land-registry-ppi.ttl
  title: Price Paid Data ontology
  type: Vocabulary
  url: vocabulary/hm-land-registry-ppi.ttl
- group: design
  href: https://artifacts.apis.io/hm-land-registry/vocabulary/hm-land-registry-ukhpi.ttl
  title: UK House Price Index ontology
  type: Vocabulary
  url: vocabulary/hm-land-registry-ukhpi.ttl
- group: design
  href: https://artifacts.apis.io/hm-land-registry/vocabulary/hm-land-registry-common.ttl
  title: HM Land Registry common ontology
  type: Vocabulary
  url: vocabulary/hm-land-registry-common.ttl
- group: build
  href: https://artifacts.apis.io/hm-land-registry/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/hm-land-registry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gov.uk/guidance/report-a-vulnerability-on-an-hm-land-registry-service-or-system
- group: start
  title: ''
  type: DeveloperPortal
  url: https://landregistry.github.io/bg-dev-pack-redesign/
- group: docs
  title: ''
  type: Documentation
  url: https://landregistry.github.io/bg-dev-pack-redesign/
- group: docs
  title: ''
  type: APIReference
  url: https://landregistry.github.io/bg-dev-pack-redesign/find-a-service-api
- group: start
  title: ''
  type: GettingStarted
  url: https://landregistry.github.io/bg-dev-pack-redesign/how-to-access-business-gateway
- group: start
  title: ''
  type: GettingStarted
  url: https://landregistry.github.io/bgtechdoc/rest/get_started/developer_guide/index.html
- group: company
  title: ''
  type: Blog
  url: https://hmlandregistry.blog.gov.uk/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gov.uk/guidance/hm-land-registry-registration-services-fees
- group: start
  title: ''
  type: SignUp
  url: https://www.gov.uk/guidance/apply-for-hm-land-registry-business-e-services
- group: commercial
  title: ''
  type: TermsOfService
  url: https://landregistry.github.io/bg-dev-pack-redesign/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gov.uk/government/organisations/land-registry/about/personal-information-charter
- group: operate
  title: ''
  type: Support
  url: https://landregistry.github.io/bg-dev-pack-redesign/contact-us
- group: operate
  title: ''
  type: Support
  url: https://www.gov.uk/guidance/join-the-business-gateway-community
- group: other
  title: ''
  type: Glossary
  url: https://landregistry.github.io/bg-dev-pack-redesign/glossary
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/LandRegistry/bg-dev-pack-redesign
- group: design
  title: ''
  type: Testing
  url: https://landregistry.github.io/bg-dev-pack-redesign/a-guide-to-testing
- group: commercial
  href: https://artifacts.apis.io/hm-land-registry/terms/hm-land-registry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hm-land-registry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hm-land-registry/privacy/hm-land-registry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hm-land-registry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hm-land-registry/eligibility/hm-land-registry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hm-land-registry-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hm-land-registry/ai-preferences/hm-land-registry-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hm-land-registry-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hm-land-registry/data-license/hm-land-registry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hm-land-registry-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: Business Gateway API requires a client certificate and account, blocking contract discovery.
  evidence:
  - status: '403'
    url: https://businessgateway.landregistry.gov.uk/bg2/api
  reason: auth-required
  state: gated
created: '2026-07-26'
description: 'HM Land Registry is the non-ministerial government department that registers the ownership of land and property in England and Wales, guaranteeing title to more than 26 million registered estates. In a United Kingdom market that has no MLS and no cooperative listing standard — residential listings are controlled by the Rightmove and Zoopla duopoly and reach them through agency CRM software — HMLR is the counterweight, and it sits at the legal foundation of the value chain rather than at the consumer end: it is the authoritative source of who owns what, what it sold for, and where its boundaries are, and every conveyancing transaction in England and Wales terminates at its register. Its API posture is genuinely and unusually good for a registry, but it is split into three tiers that should never be conflated. First, a real open layer: the landregistry.data.gov.uk platform serves a live, anonymous, unauthenticated SPARQL 1.1 endpoint plus a W3C Linked Data API over Price Paid
  Data and the UK House Price Index, with JSON/CSV/Turtle content negotiation, alongside bulk Price Paid CSVs and INSPIRE index polygons — all under the Open Government Licence v3.0 with no signup, no key and no fee. Second, a self-serve keyed tier: the Use land and property data service issues an API key automatically on account creation and exposes a documented REST API for dataset metadata and signed download URLs, but the datasets behind it require a signed licence per dataset and some are chargeable — the Registered Leases commercial licence is £5,000 a year plus VAT, and the National Polygon Service, which holds the title boundary polygons and the title number to UPRN lookup, is £20,000 a year plus VAT. A state registry selling the spatial extent of the public record back to the public is the finding, and it is recorded here plainly. Third, the Business Gateway: the B2B channel that conveyancers and their case management systems use to submit applications to change the register, order
  official copies and run priority searches. Its developer pack is fully public on GitHub Pages with eight downloadable OpenAPI 3.0/3.1 contracts and 37 SOAP XSDs, but the production host businessgateway.landregistry.gov.uk will not complete a TLS handshake without an HMLR-issued client certificate, and access requires signing a development licence and holding a business e-services account. There is no RESO Web API certification, no RESO Data Dictionary, no OData $metadata document and no Universal Property Identifier anywhere in HMLR''s stack — RESO is a North American NAR construct with no UK adoption, and HMLR''s machine-readable contracts are OpenAPI, XSD and W3C linked data instead.'
examples:
- key_count: 5
  name: HM Land Registry Application Information 1.0 Test Stubs
  slug: hm-land-registry-application-information-1.0-test-stubs
- key_count: 5
  name: HM Land Registry Attach A Document 1.0 Test Stubs
  slug: hm-land-registry-attach-a-document-1.0-test-stubs
- key_count: 5
  name: HM Land Registry Attach A Message 1.0 Test Stubs
  slug: hm-land-registry-attach-a-message-1.0-test-stubs
- key_count: 5
  name: HM Land Registry Notifications 1.0 Test Stubs
  slug: hm-land-registry-notifications-1.0-test-stubs
- key_count: 5
  name: HM Land Registry Send A Document 1.0 Test Stubs
  slug: hm-land-registry-send-a-document-1.0-test-stubs
- key_count: 5
  name: HM Land Registry Submit An Application 1.0 Test Stubs
  slug: hm-land-registry-submit-an-application-1.0-test-stubs
image: https://www.gov.uk/assets/collections/govuk-opengraph-image-4196a4d6333cf92aaf720047f56cfd91b3532d7635fc21ebcf0d5897df6b5f77.png
json_schemas:
- name: Hm Land Registry Application Accepted Priority Pending
  property_count: 1
  slug: hm-land-registry-application-accepted-priority-pending
- name: Hm Land Registry Application Accepted Priority Protected
  property_count: 1
  slug: hm-land-registry-application-accepted-priority-protected
- name: Hm Land Registry Application Attachment Failed
  property_count: 1
  slug: hm-land-registry-application-attachment-failed
- name: Hm Land Registry Application Attachment Success
  property_count: 1
  slug: hm-land-registry-application-attachment-success
- name: Hm Land Registry Application Cancelled
  property_count: 1
  slug: hm-land-registry-application-cancelled
- name: Hm Land Registry Application Completed
  property_count: 1
  slug: hm-land-registry-application-completed
- name: Hm Land Registry Application Correspondence Despatched
  property_count: 1
  slug: hm-land-registry-application-correspondence-despatched
- name: ApplicationCreationDataResponse
  property_count: 1
  slug: hm-land-registry-application-creation-data-response
- name: Hm Land Registry Application Error
  property_count: 1
  slug: hm-land-registry-application-error
- name: ApplicationInformationDataResponse
  property_count: 1
  slug: hm-land-registry-application-information-data-response
- name: Hm Land Registry Application Message Failed
  property_count: 1
  slug: hm-land-registry-application-message-failed
- name: Hm Land Registry Application Message Success
  property_count: 1
  slug: hm-land-registry-application-message-success
- name: Hm Land Registry Application Validation Failed
  property_count: 1
  slug: hm-land-registry-application-validation-failed
- name: AttachADocumentRequest
  property_count: 1
  slug: hm-land-registry-attach-adocument-request
- name: AttachAMessageRequest
  property_count: 1
  slug: hm-land-registry-attach-amessage-request
- name: BulkAcknowledgeResult
  property_count: 2
  slug: hm-land-registry-bulk-acknowledge-result
- name: DatasetHistoryResponse
  property_count: 3
  slug: hm-land-registry-dataset-history-response
- name: DatasetListResponse
  property_count: 2
  slug: hm-land-registry-dataset-list-response
- name: DatasetResponse
  property_count: 2
  slug: hm-land-registry-dataset-response
- name: DocumentUploadUrlDataResponse
  property_count: 1
  slug: hm-land-registry-document-upload-url-data-response
- name: DocumentUploadUrlRequest
  property_count: 1
  slug: hm-land-registry-document-upload-url-request
- name: DownloadResponse
  property_count: 2
  slug: hm-land-registry-download-response
- name: ECDResponseData
  property_count: 5
  slug: hm-land-registry-ecdresponse-data
- name: NotificationResponse
  property_count: 10
  slug: hm-land-registry-notification-response
- name: OfficialCopiesResponse
  property_count: 8
  slug: hm-land-registry-official-copies-response
- name: OfficialSearchAcceptedResponseData
  property_count: 5
  slug: hm-land-registry-official-search-accepted-response-data
- name: OfficialSearchCreatedResponseData
  property_count: 8
  slug: hm-land-registry-official-search-created-response-data
- name: OfficialSearchRequest
  property_count: 7
  slug: hm-land-registry-official-search-request
- name: RegisteredProprietorsResponse
  property_count: 1
  slug: hm-land-registry-registered-proprietors-response
- name: StatusDataResponse
  property_count: 1
  slug: hm-land-registry-status-data-response
- name: SubstantiveApplication
  property_count: 1
  slug: hm-land-registry-substantive-application
- name: TitleResponse
  property_count: 24
  slug: hm-land-registry-title-response
jsonld:
- class_count: 120
  name: Hm Land Registry Context
  property_count: 267
  slug: hm-land-registry-context
layout: provider
modified: '2026-10-06'
name: HM Land Registry
nav: Providers
network: true
overview: 'HM Land Registry publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Business Gateway API, Application information API, Attach a document API, and 15 more. Tagged areas include Real Estate, United Kingdom, Land Registry, Open Data, and Title.


  The HM Land Registry catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HM Land Registry''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, support, sandbox, and 71 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: HM Land Registry API Rules
  rule_count: 69
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 13
  slug: hm-land-registry-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 13.3
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.78
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 85.7
      derived: 1
      marker_coverage: 7.1
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hm-land-registry/hm-land-registry-2026-08-07T170236.png
security:
- kind: authentication
  name: HM Land Registry Authentication
  slug: hm-land-registry-authentication
  summary_line: http/apiKey/none · 5 schemes
- kind: domain-security
  name: HM Land Registry Domain Security
  slug: hm-land-registry-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: HM Land Registry Vulnerability Disclosure
  slug: hm-land-registry-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: check-a-title-before-you-order
  slug: hm-land-registry-check-a-title-before-you-order
  url: https://artifacts.apis.io/hm-land-registry/skills/hm-land-registry-check-a-title-before-you-order.md
- name: download-bulk-property-ownership-datasets
  slug: hm-land-registry-download-bulk-property-datasets
  url: https://artifacts.apis.io/hm-land-registry/skills/hm-land-registry-download-bulk-property-datasets.md
- name: lodge-an-application-to-change-the-land-register
  slug: hm-land-registry-lodge-an-application-to-change-the-register
  url: https://artifacts.apis.io/hm-land-registry/skills/hm-land-registry-lodge-an-application-to-change-the-register.md
- name: Query open Price Paid Data and the House Price Index
  slug: hm-land-registry-query-open-price-paid-data
  url: https://artifacts.apis.io/hm-land-registry/skills/hm-land-registry-query-open-price-paid-data.md
slug: hm-land-registry
tags:
- Real Estate
- United Kingdom
- Land Registry
- Open Data
- Title
- Conveyancing
- Property Records
- Price Paid Data
- Linked Data
- Geospatial
- Government
- PropTech
website: https://www.gov.uk/government/organisations/land-registry
---
