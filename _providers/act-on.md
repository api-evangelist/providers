---
access_model:
  confidence: high
  label: Paid plan plus a free developer sandbox by request
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - sandbox
  - authentication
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 0
  name: Act-On Agentic Access
  operation_count: 157
  slug: act-on-agentic-access
  summary_line: 157 operations · 80 acting
api_count: 4
apis:
- description: Outgoing webhook event surface — nineteen documented event types across contacts, consent, deliverability, lead scoring, subscriptions, automated programs, messaging, forms and CRM connections. Payloa
  name: Act-On Outgoing Webhooks
  slug: act-on-outgoing-webhooks
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Account API from Act-On — 1 operation(s) for account.
  name: Act-On Account API
  phrasing_intents:
  - id: get-defined-email-senders
    intent: List email senders defined for the account
    question: Which email addresses are set up as senders on my account?
  phrasing_ops: 1
  slug: act-on-account-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Campaigns API from Act-On — 2 operation(s) for campaigns.
  name: Act-On Campaigns API
  phrasing_intents:
  - id: get-campaign
    intent: Get a campaign
    question: How do I look up one email campaign by ID?
  - id: get-campaigns-list
    intent: List email campaigns
    question: Which email campaigns exist in my account?
  phrasing_ops: 2
  slug: act-on-campaigns-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: Custom Data Dataset API
  name: Act-On Custom Data Dataset API
  phrasing_intents:
  - id: createDataset
    intent: Create a dataset for a custom object schema
    question: How do I create an empty dataset for a custom object schema?
  - id: describeDataset
    intent: Get a dataset's details
    question: What are the details of a custom object dataset?
  - id: updateDataset
    intent: Rename or redescribe a dataset
    question: How do I rename an existing custom object dataset?
  - id: deleteDataset
    intent: Delete a dataset and its data
    question: How do I permanently remove a custom object dataset?
  - id: ingestJsonStream
    intent: Ingest a JSON stream into a dataset
    question: How do I load a JSON data stream into a custom object dataset?
  - id: ingestFile
    intent: Ingest a CSV or JSON file into a dataset
    question: How do I upload a CSV or JSON file into a custom object dataset?
  - id: validateFile
    intent: Validate a file against a custom object schema
    question: How do I check a file against a custom object schema without ingesting it?
  - id: listDatasetsBySchemaId
    intent: List all datasets for a custom object schema
    question: Which datasets exist for a given custom object schema?
  phrasing_ops: 12
  slug: act-on-custom-data-dataset-api-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: Custom Data Query API
  name: Act-On Custom Data Query API
  phrasing_intents:
  - id: queryData
    intent: Query a custom object dataset with a contact context join
    question: How do I pull custom object records joined with the contact context?
  - id: internalQueryData
    intent: Query a custom object dataset internally
    question: How do I query a custom object dataset without contact context?
  - id: cacheHydrationPreflight
    intent: Preload caches for a custom object query
    question: How do I warm up the cache before querying a custom object dataset?
  phrasing_ops: 3
  slug: act-on-custom-data-query-api-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: Custom Data Schema API
  name: Act-On Custom Data Schema API
  phrasing_intents:
  - id: getSchema
    intent: Get a custom data schema
    question: What fields and data type does a custom object schema have?
  - id: updateSchema
    intent: Update a custom data schema
    question: How do I rename a custom object schema or change its description?
  - id: deleteSchema
    intent: Delete a custom data schema
    question: How do I delete one custom object schema?
  - id: updateFields
    intent: Update field properties of a custom object
    question: How do I change the properties of fields on a custom object?
  - id: addFields
    intent: Add fields to a Custom Data schema
    question: How do I add new fields to a custom object schema?
  - id: deleteFields
    intent: Delete fields from a Custom Data schema
    question: How do I remove fields from a custom object schema?
  - id: createSchema
    intent: Create a custom object schema
    question: How do I create a new custom object schema?
  - id: getAllSchemas
    intent: List all custom data schemas
    question: What custom objects exist in my account?
  phrasing_ops: 9
  slug: act-on-custom-data-schema-api-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Ete API from Act-On — 1 operation(s) for ete.
  name: Act-On Ete API
  phrasing_intents:
  - id: ete-request
    intent: Send an email template to a contact
    question: How do I send an email template to a contact?
  phrasing_ops: 1
  slug: act-on-ete-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Footer API from Act-On — 3 operation(s) for footer.
  name: Act-On Footer API
  phrasing_intents:
  - id: get-footer-list
    intent: List account footers
    question: Which footers are available in my account?
  - id: get-a-footer
    intent: Get a footer by ID
    question: How do I fetch a single footer when I know its ID?
  - id: delete-a-footer
    intent: Delete a footer
    question: How do I remove a footer I no longer use?
  - id: update-a-footer
    intent: Update a footer
    question: Can I change the HTML or text of an existing footer?
  - id: add-a-new-footer
    intent: Add a footer
    question: How do I add a new footer to my account?
  phrasing_ops: 5
  slug: act-on-footer-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Form API from Act-On — 3 operation(s) for form.
  name: Act-On Form API
  phrasing_intents:
  - id: get-form-list
    intent: List forms in the Forms repository
    question: Which forms are in my Forms repository?
  - id: get-classic-form-urls
    intent: Get promotional URLs for a classic form
    question: What promotional URLs are attached to a classic form?
  - id: get-form-report
    intent: Get a report for a form
    question: How do I get a report on a form's performance?
  phrasing_ops: 3
  slug: act-on-form-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Header API from Act-On — 3 operation(s) for header.
  name: Act-On Header API
  phrasing_intents:
  - id: get-header-list
    intent: List account headers
    question: Which headers are in my account?
  - id: get-a-header
    intent: Get an account header
    question: How do I view one header by its ID?
  - id: update-a-header
    intent: Update an account header
    question: Can I change the text of an existing header?
  - id: delete-a-header
    intent: Delete an account header
    question: How do I remove a header from my account?
  - id: add-a-header
    intent: Add an account header
    question: Can I create a new header for my account?
  phrasing_ops: 5
  slug: act-on-header-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Image API from Act-On — 2 operation(s) for image.
  name: Act-On Image API
  phrasing_intents:
  - id: get-image-list
    intent: List images in the account
    question: Which images are stored in my account?
  - id: add-an-image
    intent: Upload an image
    question: How do I upload a new image to my account?
  - id: get-an-image
    intent: Get an image by ID
    question: How do I retrieve one image by its ID?
  - id: update-an-image
    intent: Replace an image
    question: How do I replace an image that already exists?
  - id: delete-an-image
    intent: Delete an image
    question: How do I delete an image from my account?
  phrasing_ops: 5
  slug: act-on-image-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The List API from Act-On — 13 operation(s) for list.
  name: Act-On List API
  phrasing_intents:
  - id: get-contact-history-and-score
    intent: Get a contact's history facts
    question: How do I see the history facts for a contact on my list?
  - id: get-contact-record
    intent: Get a contact record
    question: How do I download a single contact record from a list?
  - id: delete-a-contact
    intent: Delete a contact from a list
    question: How do I remove a contact from a list?
  - id: update-a-contact-by-record-id
    intent: Update a contact by record ID
    question: How do I change a contact's fields when I know their record ID?
  - id: delete-records-from-a-list
    intent: Delete several contacts from a list
    question: How do I remove many contacts from a list at once?
  - id: add-a-contact
    intent: Add a contact to a list
    question: How do I add a new contact to a list?
  - id: upsert-a-contact-record-by-email
    intent: Upsert a contact by email
    question: How do I update a contact if I know their email address?
  - id: get-contact-record-id-based-on-cookie-value
    intent: Find a contact by cookie ID
    question: How do I find a contact record ID from a cookie ID?
  phrasing_ops: 21
  slug: act-on-list-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Logo API from Act-On — 2 operation(s) for logo.
  name: Act-On Logo API
  phrasing_intents:
  - id: get-logo-list
    intent: List account logos
    question: Which logo images are in my account?
  - id: add-a-logo
    intent: Add a logo image or URL
    question: How do I upload a company logo to my account?
  - id: get-a-logo
    intent: Get one account logo
    question: What are the details of a specific logo in my account?
  - id: update-a-logo
    intent: Update an existing logo
    question: How do I change the target URL on a logo I already have?
  - id: delete-a-logo
    intent: Delete an account logo
    question: How do I remove a logo from my account?
  phrasing_ops: 5
  slug: act-on-logo-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Media API from Act-On — 7 operation(s) for media.
  name: Act-On Media API
  phrasing_intents:
  - id: get-media-list
    intent: List media files in my account
    question: Which media files have I uploaded to my account?
  - id: get-media-file
    intent: Get a path to a media file
    question: How do I get a download link for a media file I uploaded?
  - id: update-media-file
    intent: Replace an existing media file
    question: How do I upload a new version of a media file I already uploaded?
  - id: delete-a-media-object
    intent: Delete a media file
    question: How do I delete a media file from my account?
  - id: add-a-media-file
    intent: Add a media file to my account
    question: How do I upload a new media file to my account?
  - id: get-media-report
    intent: Get a media report
    question: What does the media report for a file show?
  - id: get-media-message-report
    intent: Get the message report for a media file
    question: Which messages were sent about a media file?
  - id: get-a-media-view-report
    intent: Get the view report for a media file
    question: Who viewed a media file and when?
  phrasing_ops: 9
  slug: act-on-media-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Medialink API from Act-On — 1 operation(s) for medialink.
  name: Act-On Medialink API
  phrasing_intents:
  - id: add-a-media-link
    intent: Add a trackable media link
    question: How do I add a new video URL to my media library?
  phrasing_ops: 1
  slug: act-on-medialink-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Message API from Act-On — 8 operation(s) for message.
  name: Act-On Message API
  phrasing_intents:
  - id: get-message-report
    intent: Get a message's delivery report
    question: How did a sent email perform overall?
  - id: get-message-report-drilldown
    intent: Get a drilldown of a message's delivery
    question: How many recipients opened a particular email?
  - id: get-message-report-by-time-period
    intent: Get a message rollup report
    question: What are my overall email delivery numbers for a month?
  - id: get-message-list
    intent: List sent, draft and template messages
    question: Which of my sent messages are still scheduled?
  - id: add-new-template-or-draft-message
    intent: Create a draft or template message
    question: How do I save a new email draft or template?
  - id: send-a-message
    intent: Send an email message
    question: How do I send a saved template to a list?
  - id: resend-a-message
    intent: Resend a previously sent message
    question: Can I resend an email to the same recipients?
  - id: update-template-or-draft-message
    intent: Update a draft or template message
    question: How do I edit the subject of a saved email template?
  phrasing_ops: 10
  slug: act-on-message-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Page API from Act-On — 4 operation(s) for page.
  name: Act-On Page API
  phrasing_intents:
  - id: get-landing-page-list
    intent: List landing pages
    question: Which landing pages exist in my account?
  - id: get-landing-page
    intent: Get a landing page
    question: How do I view the details of one landing page?
  - id: delete-landing-page
    intent: Delete a landing page
    question: How do I delete a landing page?
  - id: get-landing-page-urls
    intent: Get a landing page's URLs
    question: What URLs does a landing page have?
  - id: get-landing-page-report
    intent: Get a landing page's report
    question: How do I get performance stats for a landing page?
  phrasing_ops: 5
  slug: act-on-page-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Program API from Act-On — 1 operation(s) for program.
  name: Act-On Program API
  phrasing_intents:
  - id: get-list-of-programs
    intent: List programs of a given type
    question: Which automated programs and webinars exist in my account?
  phrasing_ops: 1
  slug: act-on-program-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Seokeywords API from Act-On — 1 operation(s) for seokeywords.
  name: Act-On Seokeywords API
  phrasing_intents:
  - id: get-seo-keywords
    intent: List SEO keywords
    question: What SEO keywords are defined in my account?
  phrasing_ops: 1
  slug: act-on-seokeywords-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Seoreport API from Act-On — 1 operation(s) for seoreport.
  name: Act-On Seoreport API
  phrasing_intents:
  - id: get-a-new-seo-report
    intent: Run an SEO report on a website
    question: How do I run an SEO report on a website?
  phrasing_ops: 1
  slug: act-on-seoreport-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Subscription API from Act-On — 3 operation(s) for subscription.
  name: Act-On Subscription API
  phrasing_intents:
  - id: set-multiple-subscriptions-by-email-address
    intent: Add or remove records from a category
    question: How do I add several records to a subscription category at once?
  - id: update-subscription-by-email
    intent: Opt a subscriber in or out of a category
    question: How do I opt a subscriber out of a category by email?
  - id: get-subscription-opt-outs-by-category
    intent: List records opted out of a category
    question: Which subscribers opted out of a given category?
  - id: get-subscription-categories
    intent: List subscription categories
    question: What subscription categories exist in my account?
  phrasing_ops: 4
  slug: act-on-subscription-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Token API from Act-On — 1 operation(s) for token.
  name: Act-On Token API
  phrasing_intents:
  - id: grant-type-password-scott
    intent: Exchange username and password for tokens
    question: How does the Scott token endpoint issue access tokens?
  - id: Grant-TypePassword
    intent: Get tokens with username and password
    question: How do I get an access token using my username, password and client credentials?
  phrasing_ops: 2
  slug: act-on-token-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Ucl API from Act-On — 30 operation(s) for ucl.
  name: Act-On Ucl API
  phrasing_intents:
  - id: import-contacts
    intent: Import contacts from a CSV
    question: How do I bulk import contacts from a CSV into Act-On?
  - id: get-import-definitions
    intent: List import definitions
    question: What import definitions are set up for my account?
  - id: create-an-import-definition
    intent: Create an import definition
    question: How do I define how a CSV of contacts maps to Act-On fields?
  - id: get-import-definition-by-id
    intent: Get an import definition
    question: What field mappings does a particular import definition use?
  - id: update-an-import-definition
    intent: Update an import definition
    question: Can I change the field mappings of an existing import definition?
  - id: delete-import-definition-by-id
    intent: Delete an import definition
    question: How do I remove an import definition I no longer use?
  - id: get-import-status
    intent: Check an import's status
    question: Has my contact import finished?
  - id: get-contacts-from-the-act-on-contacts-list
    intent: List contacts in the contacts list
    question: Which contacts are in my Act-On contacts list?
  phrasing_ops: 46
  slug: act-on-ucl-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The User API from Act-On — 3 operation(s) for user.
  name: Act-On User API
  phrasing_intents:
  - id: delete-account-user
    intent: Delete one user from an account
    question: How do I remove a single user from my account?
  - id: create-new-account-user
    intent: Create users for an account
    question: How do I add new users to my account?
  - id: delete-account-users
    intent: Delete several users from an account
    question: How do I bulk delete users from my account?
  phrasing_ops: 3
  slug: act-on-user-api
- baseURL: https://api.actonsoftware.com
  baseurl_source: declared
  description: The Custom Events API from Act-On — 2 operation(s) for custom events.
  name: Act-On Custom Events API
  phrasing_intents:
  - id: upload-custom-events
    intent: Upload custom events from a file
    question: How do I upload a file of custom events to the Fact API?
  - id: get-upload-custom-event-status
    intent: Check a custom event upload
    question: Has my custom event upload finished processing?
  phrasing_ops: 2
  slug: act-on-custom-events-api
artifact_total: 53
asyncapis:
- description: ''
  name: Act On Webhooks
  slug: act-on-webhooks
collections:
- collection_type: open
  name: Custom Objects Service
  slug: open-act-on-custom-objects-service
- collection_type: open
  name: oauth
  slug: open-act-on-oauth
- collection_type: open
  name: act-on-api-raw-body
  slug: open-act-on-raw-body-api
- collection_type: open
  name: act-on-api-1
  slug: open-act-on-rest-api
common:
- group: agent
  href: https://artifacts.apis.io/act-on/agentic-access/act-on-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/act-on-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/act-on/rules/act-on-rules.yml
  title: ''
  type: Spectral
  url: rules/act-on-rules.yml
- group: design
  href: https://artifacts.apis.io/act-on/json-ld/act-on-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/act-on-context.jsonld
- group: design
  href: https://artifacts.apis.io/act-on/vocabulary/act-on-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/act-on-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/act-on/lifecycle/act-on-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/act-on-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/act-on/well-known/act-on-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/act-on-status-security.txt
- group: agent
  href: https://artifacts.apis.io/act-on/well-known/act-on-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/act-on-well-known.yml
- group: other
  href: https://artifacts.apis.io/act-on/hosts/act-on-hosts.yml
  title: ''
  type: Hosts
  url: hosts/act-on-hosts.yml
- group: build
  href: https://artifacts.apis.io/act-on/integrations/act-on-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/act-on-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/act-on/vendors/act-on-vendors.yml
  title: ''
  type: Vendors
  url: vendors/act-on-vendors.yml
- group: company
  href: https://success.act-on.com/acton/media/9883/act-on-newsletter-sign-up
  title: ''
  type: Newsroom
  url: https://success.act-on.com/acton/media/9883/act-on-newsletter-sign-up?_gl=1*kiea2h*_gcl_au*NTc3NDg3NDY1LjE3MzEwMTAzNDE.*_ga*MTk3MjAyNjY1OC4xNzA3NDEzOTc1*_ga_FP4DJNBFP3*MTczNDQ5MTI5NC4xODguMS4xNzM0NDkyNDc0LjUxLjAuMA..
- group: other
  title: ''
  type: Leadership
  url: https://act-on.com/leadership/
- group: other
  href: https://artifacts.apis.io/act-on/capabilities/act-on-capability-edges.yml
  title: Act-On Business Capability Map
  type: CapabilityMap
  url: capabilities/act-on-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/act-on/overlays/act-on-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/act-on-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/act-on/overlays/act-on-raw-body-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/act-on-raw-body-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/act-on/overlays/act-on-oauth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/act-on-oauth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/act-on/overlays/act-on-custom-objects-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/act-on-custom-objects-service-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://act-on.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.act-on.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.act-on.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.act-on.com/reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.act-on.com/reference/request-a-developer-account
- group: operate
  title: ''
  type: HelpCenter
  url: https://connect.act-on.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://act-on.com/product/services/support-packages/
- group: company
  title: ''
  type: Blog
  url: https://act-on.com/learn/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://act-on.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://act-on.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://act-on.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.act-on.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://connect.act-on.com/hc/en-us/categories/13386837131927-What-s-New
- group: agent
  href: https://artifacts.apis.io/act-on/llms/act-on-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/act-on-llms.txt
- group: auth
  href: https://artifacts.apis.io/act-on/authentication/act-on-authentication.yml
  title: ''
  type: Authentication
  url: authentication/act-on-authentication.yml
- group: design
  href: https://artifacts.apis.io/act-on/conventions/act-on-conventions.yml
  title: ''
  type: Conventions
  url: conventions/act-on-conventions.yml
- group: design
  href: https://artifacts.apis.io/act-on/errors/act-on-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/act-on-problem-types.yml
- group: design
  href: https://artifacts.apis.io/act-on/conformance/act-on-conformance.yml
  title: ''
  type: Conformance
  url: conformance/act-on-conformance.yml
- group: design
  href: https://artifacts.apis.io/act-on/lifecycle/act-on-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/act-on-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/act-on/data-model/act-on-data-model.yml
  title: ''
  type: DataModel
  url: data-model/act-on-data-model.yml
- group: operate
  href: https://artifacts.apis.io/act-on/rate-limits/act-on-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/act-on-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/act-on/plans/act-on-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/act-on-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/act-on/sandbox/act-on-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/act-on-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/act-on/changelog/act-on-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/act-on-changelog.yml
- group: design
  href: https://artifacts.apis.io/act-on/asyncapi/act-on-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/act-on-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/act-on/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/act-on/mcp/act-on-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/act-on-mcp.yml
- group: auth
  href: https://artifacts.apis.io/act-on/security/act-on-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/act-on-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/act-on/security/act-on-trust-center.yml
  title: ''
  type: Compliance
  url: security/act-on-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/act-on/security/act-on-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/act-on-domain-security.yml
- group: other
  href: https://artifacts.apis.io/act-on/privacy/act-on-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/act-on-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/act-on/compliance/act-on-compliance.yml
  title: ''
  type: Attestations
  url: compliance/act-on-compliance.yml
created: '2026-07-17'
description: 'Act-On Software is a cloud-based marketing automation platform used by B2B and B2C marketing teams for email marketing, lead generation and nurturing, landing pages and forms, website visitor tracking, lead scoring and segmentation, custom data, and campaign reporting. Act-On publishes four OpenAPI 3.1 documents through its developer portal covering 158 operations on one gateway host (https://api.actonsoftware.com, with an EU region at api-eu.actonsoftware.com): the legacy form-encoded /api/1 surface, the newer JSON Act-On Contacts layer at /ucl/v2, a transactional email endpoint at /ete/v1, and a separately versioned Custom Objects Service at /custom-objects/v1 that is in request-only beta. Authentication is OAuth 2.0 with password, refresh_token and authorization_code grants and no scopes. Act-On also ships a signed outgoing-webhook event surface with nineteen documented event types. Added to the API Evangelist network from a Norwest Venture Partners portfolio lead and enriched
  from Act-On''s public developer surface.'
finops:
- has_sources: true
  method: derived
  name: Act-On Finops
  primary_unit: subscription
  service_category: ''
  slug: act-on-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/act-on.png
json_schemas:
- name: CreateDatasetRequestDTO
  property_count: 3
  slug: act-on-create-dataset-request-dto
- name: CreateSchemaRequestDTO
  property_count: 11
  slug: act-on-create-schema-request-dto
- name: DataQueryRequestDTO
  property_count: 13
  slug: act-on-data-query-request-dto
- name: DeleteRecordsRequestDTO
  property_count: 3
  slug: act-on-delete-records-request-dto
- name: FieldDefinitionDTO
  property_count: 7
  slug: act-on-field-definition-dto
- name: UpdateDatasetRequestDTO
  property_count: 3
  slug: act-on-update-dataset-request-dto
- name: ValidationRequestDTO
  property_count: 2
  slug: act-on-validation-request-dto
jsonld:
- class_count: 12
  name: Act On Context
  property_count: 56
  slug: act-on-context
layout: provider
modified: '2026-08-13'
name: Act-On
nav: Providers
network: true
overview: 'Act-On publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Campaigns API, Custom Data Dataset API, and 22 more. Tagged areas include Company, Marketing, Marketing Automation, Email Marketing, and Email.


  The Act-On catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Act-On''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 42 more developer resources.'
plans:
- name: Act-On Plans Pricing
  plan_count: 2
  slug: act-on-plans-pricing
- name: Act-On Price Estimates
  plan_count: 0
  slug: act-on-price-estimates
random_paper: 18
rate_limits:
- limit_count: 4
  name: Act-On Rate Limits
  slug: act-on-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Act-On API Rules
  rule_count: 14
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 4
  slug: act-on-rules
scopes:
- name: Act-On Scopes
  scope_count: 0
  slug: act-on-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 76.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 15.1
      score: 41.5
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 67.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.61
  coverage:
    artifact_dirs: 42
    catalog_earned: 83.8
    catalog_earned_first_party: 20.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 81.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/act-on/act-on-2026-07-25T181520.png
security:
- kind: authentication
  name: Act-On Authentication
  slug: act-on-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Act-On Domain Security
  slug: act-on-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Act-On Trust Center
  slug: act-on-trust-center
  summary_line: ISO 27001, HIPAA, TX-RAMP, TRUSTe
skill_count: 5
skills:
- name: act-on-build-segment
  slug: act-on-build-segment
  url: https://artifacts.apis.io/act-on/skills/act-on-build-segment.md
- name: act-on-custom-data-ingest
  slug: act-on-custom-data-ingest
  url: https://artifacts.apis.io/act-on/skills/act-on-custom-data-ingest.md
- name: act-on-import-contacts
  slug: act-on-import-contacts
  url: https://artifacts.apis.io/act-on/skills/act-on-import-contacts.md
- name: act-on-manage-consent
  slug: act-on-manage-consent
  url: https://artifacts.apis.io/act-on/skills/act-on-manage-consent.md
- name: act-on-send-email-campaign
  slug: act-on-send-email-campaign
  url: https://artifacts.apis.io/act-on/skills/act-on-send-email-campaign.md
slug: act-on
tags:
- Company
- Marketing
- Marketing Automation
- Email Marketing
- Email
- Marketing Technology
- Lead Generation
- Campaign Management
- Customer Data
- Webhook
website: https://act-on.com
---
