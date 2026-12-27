---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Nutshell Agentic Access
  operation_count: 116
  slug: nutshell-agentic-access
  summary_line: 116 operations · 47 acting
api_count: 7
apis:
- description: Nutshell's original JSON-RPC API, available since 2010. Nutshell states it is no longer adding new endpoints to this API but continues to support existing customers, making it a maintenance-only surfa
  name: Nutshell Legacy JSON-RPC API
  slug: json-rpc
- description: 'A GraphQL endpoint served at https://app.nutshell.com/graphql. Nutshell''s API authentication guide names GraphQL alongside REST and JSON-RPC as an authenticated surface. Introspection is gated: an ano'
  name: Nutshell GraphQL API
  slug: graphql
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Meetings, calls and logged interactions attached to Nutshell records, plus the activity type reference. 5 operation(s) across 3 path(s).
  name: Nutshell Activities API
  phrasing_intents:
  - id: afbafbf6832a5c50439963afb493230f
    intent: Search activities
    question: Can I find activities for a specific participant?
  - id: 245ac4db7d1ce9919113871e1fd9d14c
    intent: Create activities
    question: How do I log a call or email as an activity?
  - id: 386cd1704288a91f21d7ea531d7cdcf6
    intent: Get an activity
    question: What are the details of one activity?
  - id: cc696feb60257dd8d550082b06513c14
    intent: Update an activity
    question: Can I edit an activity after it's created?
  - id: e09bcf63999a97ba02d8f461039bbba2
    intent: List activity types
    question: What activity types can I log?
  phrasing_ops: 5
  slug: nutshell-activities-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Email-marketing audiences — static lists of contacts used to organize people for marketing sends. 2 operation(s) across 1 path(s).
  name: Nutshell Audiences API
  phrasing_intents:
  - id: 0e172d1fdc100344130d7c677ea0b498
    intent: List email marketing audiences
    question: Which email marketing audiences exist in my instance?
  - id: 9e1046e87d298eda177cb6323ddaa01c
    intent: Create an email marketing audience
    question: How do I group leads and contacts into a marketing audience?
  phrasing_ops: 2
  slug: nutshell-audiences-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Competitor records and the lead-to-competitor relationships (competitor maps) attached to a lead. 6 operation(s) across 4 path(s).
  name: Nutshell Competitors API
  phrasing_intents:
  - id: c7625772e8320ae9d155b40b1974291b
    intent: Get a competitor
    question: How do I look up a competitor by ID?
  - id: 3013cdcf2331b70ff8d2cebc7a4c3c81
    intent: Search competitors
    question: How do I find a competitor by name?
  - id: b1d85dde464bf9f894809bdafc72560e
    intent: Get a lead-competitor relationship
    question: How do I see which lead is mapped to a competitor?
  - id: 851afdd2aef2a992349827409b2e6771
    intent: Remove a lead-competitor relationship
    question: How do I unlink a lead from a competitor?
  - id: ba720a5972ac5167437e05f71e3592d0
    intent: Update a lead-competitor relationship
    question: How do I change the lead mapped to a competitor?
  - id: e1accd46a9067a71fe5617536bda2103
    intent: List lead-competitor relationships
    question: Which leads are mapped to competitors?
  phrasing_ops: 6
  slug: nutshell-competitors-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Marketing email editions — individual email sends and their metadata. 2 operation(s) across 2 path(s).
  name: Nutshell Editions API
  phrasing_intents:
  - id: 4a302c8065d7f9015251d17f23bb237e
    intent: List editions
    question: What editions are available?
  - id: 7975bcc74536182c42a0ceca95dcbc35
    intent: Get an edition
    question: How do I look up one edition by ID?
  phrasing_ops: 2
  slug: nutshell-editions-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Individual email messages recorded against Nutshell records. 1 operation(s) across 1 path(s).
  name: Nutshell Emails API
  phrasing_intents:
  - id: 43ba2d674b5cc459bb8cdf42698d303f
    intent: Get an email
    question: How do I fetch one email by its ID?
  phrasing_ops: 1
  slug: nutshell-emails-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Nutshell Forms and their fields, including the field IDs used in each published form. 3 operation(s) across 3 path(s).
  name: Nutshell Forms API
  phrasing_intents:
  - id: b0fec1131366b61118593ec9e86a4c9e
    intent: List forms
    question: Which forms exist in my account?
  - id: c150c11fa75e601f12a5d0c3291b7e9c
    intent: Get a form
    question: What fields does a particular form contain?
  - id: 8218d4f193a6ef911f41a9ffdfbd4eb4
    intent: Get a form field
    question: Can I look up a single form field by its ID?
  phrasing_ops: 3
  slug: nutshell-forms-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: The industry reference list used to classify accounts. 1 operation(s) across 1 path(s).
  name: Nutshell Industries API
  phrasing_intents:
  - id: 3d6ab32d8162c8d9fd58cd0f40888de4
    intent: Look up an industry by ID
    question: How do I look up an industry when I have its ID?
  phrasing_ops: 1
  slug: nutshell-industries-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Invoice documents, their status transitions and payment/completion metadata. 3 operation(s) across 3 path(s).
  name: Nutshell Invoices API
  phrasing_intents:
  - id: b9c9d23692da5d58d025a29911416b8f
    intent: Get an invoice
    question: How do I look up one invoice by its ID?
  - id: d35e25a23af6446bdc10dffb07a59c79
    intent: Mark an invoice paid or revoked
    question: How do I mark an invoice as paid?
  - id: 44a63cb9277feafb979ccef9038cd6d5
    intent: List invoices
    question: Which invoices were sent to a particular lead?
  phrasing_ops: 3
  slug: nutshell-invoices-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: 'Sales opportunities: create, read, update, close, reopen, watch, stage and stageset assignment, installments, reports and lead custom fields. 25 operation(s) across 19 path(s).'
  name: Nutshell Leads API
  phrasing_intents:
  - id: b1d85dde464bf9f894809bdafc72560e
    intent: Get a lead-competitor relationship
    question: How do I look up which competitor a lead is mapped to?
  - id: 851afdd2aef2a992349827409b2e6771
    intent: Delete a lead-competitor relationship
    question: How do I remove a competitor map from a lead?
  - id: ba720a5972ac5167437e05f71e3592d0
    intent: Update a lead-competitor relationship
    question: Can I change the competitor a lead is mapped to?
  - id: e1accd46a9067a71fe5617536bda2103
    intent: List lead-competitor relationships
    question: Which leads are mapped to competitors?
  - id: 83433994d9721607dea58b99daf963ee
    intent: Get a lead's custom fields
    question: What custom fields are set on a lead?
  - id: 653f973376f3b7ecfdf95585605ddc40
    intent: List custom fields available for leads
    question: Which custom fields can I add to leads?
  - id: 91e474dc9fbb7fc3414b76130994d575
    intent: Create a custom field for leads
    question: How do I add a new custom field to leads?
  - id: 8e55836889bb7d432d5fe3d9bfe608b7
    intent: Get a lead
    question: How do I look up one lead by ID?
  phrasing_ops: 25
  slug: nutshell-leads-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Market records used to segment Nutshell data. 2 operation(s) across 2 path(s).
  name: Nutshell Markets API
  phrasing_intents:
  - id: 1ea697bdc341c343978370e0465ec30a
    intent: Get a market by ID
    question: How do I look up one market by its ID?
  - id: 9768a284fcd11af320b20036afca17d6
    intent: List markets
    question: What markets are available?
  phrasing_ops: 2
  slug: nutshell-markets-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Free-text notes attached to accounts, contacts and leads, with delete and undelete. 5 operation(s) across 3 path(s).
  name: Nutshell Notes API
  phrasing_intents:
  - id: 7cda4297fad55a1bd186049667840325
    intent: Get a note
    question: How do I read one note by its ID?
  - id: 836127953fcc40da01ecc8c605bad12a
    intent: Delete a note
    question: How do I delete a note?
  - id: 56325ab1a38cdcc6bcbbdbe540a78907
    intent: Restore a deleted note
    question: How do I undelete a note I deleted?
  - id: c855c6708aa8bb59e12dd00ac6afbd04
    intent: List notes
    question: What notes do I have?
  - id: d75ec624406914f4ac17a0cf1fc38d05
    intent: Create a note
    question: How do I create a note?
  phrasing_ops: 5
  slug: nutshell-notes-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: The product catalog and product maps — instances of a product attached to a lead with quantity and custom pricing. 8 operation(s) across 6 path(s).
  name: Nutshell Products API
  phrasing_intents:
  - id: e524bd8b37d52ef8fa586cadacfbbe63
    intent: Get a product
    question: How do I look up a product by its ID?
  - id: 1fb8ea517bd0df4cfe5fedda69e56084
    intent: Delete a product
    question: How do I delete a product?
  - id: 799d14014dfe97d25006bd23aa1955de
    intent: Restore a deleted product
    question: How do I bring back a product I deleted?
  - id: 09a50065f621a61a55b5bc5c0df3f338
    intent: List products
    question: What products do I have in my catalog?
  - id: 741f6e4eb5abcbdfc94754dd76257d9e
    intent: Get a product on a lead
    question: How do I see which product a lead has?
  - id: 427685c90f14ed7ca22515715a03b4e4
    intent: Update a product on a lead
    question: How do I change the quantity or price of a product on a lead?
  - id: 7aa410de8a00f46edf22043fee324e39
    intent: Remove a product from a lead
    question: How do I take a product off a lead?
  - id: 4bc737ff6f91aab43dc7617f2c36ab3c
    intent: List products on leads
    question: Which products are attached to leads?
  phrasing_ops: 8
  slug: nutshell-products-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Quote documents, their status transitions, and creating an invoice from a quote. 4 operation(s) across 4 path(s).
  name: Nutshell Quotes API
  phrasing_intents:
  - id: 4c251930a518927960cce7d1211a0945
    intent: Get a quote
    question: Can I fetch one quote by its ID?
  - id: 9809f001604e5cbe8f478e14b6ec6295
    intent: Update a quote's status
    question: How do I mark a quote as sent or accepted?
  - id: 8ce989ecb071d43420747aa852f155db
    intent: Create an invoice from a quote
    question: Can I turn a quote into an invoice?
  - id: 1aee48fe1472d38116c60c87e2ca4161
    intent: List quotes
    question: Which quotes have been sent to a particular lead?
  phrasing_ops: 4
  slug: nutshell-quotes-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Lead sources — how leads arrive at your website and learn about your business. 4 operation(s) across 3 path(s).
  name: Nutshell Sources API
  phrasing_intents:
  - id: 4d0d83bd963cdf17734d5dacc8fe4235
    intent: Delete a lead source
    question: How do I remove a lead source I no longer use?
  - id: 80894cc152322d74d5a4115aca5297f9
    intent: Restore a deleted lead source
    question: Can I bring back a source I deleted by mistake?
  - id: 2d07cb07b45de2ae13701b873b26cf9e
    intent: List lead sources
    question: What lead sources are available for tracking leads?
  - id: cd431c40f2b57127c71b15044d270a13
    intent: Create a lead source
    question: How do I add a new source to track where leads come from?
  phrasing_ops: 4
  slug: nutshell-sources-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Tags used to group leads, contacts and accounts, with delete and undelete. 4 operation(s) across 3 path(s).
  name: Nutshell Tags API
  phrasing_intents:
  - id: 796b8e738949a2a0563da5032e29a12c
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  - id: 422aa2c0d6493b41248e46c6ac93a43b
    intent: List tags
    question: What tags exist in my instance?
  - id: 88c135d662e0a79e2a0c5fdf337ba537
    intent: Create a tag
    question: How do I create a new tag to group leads?
  - id: f09a0e050d70fe8d55b68a0ddddd3df0
    intent: Restore a deleted tag
    question: Can I bring back a tag I deleted by mistake?
  phrasing_ops: 4
  slug: nutshell-tags-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Tasks assigned to Nutshell users, including assignee updates. 5 operation(s) across 2 path(s).
  name: Nutshell Tasks API
  phrasing_intents:
  - id: 04c249286f1032bdf6d8178e0e9f384c
    intent: Get a task
    question: How do I look up one task by its ID?
  - id: 8df89ef1ffa672b94c860d2b6b77ee16
    intent: Delete a task
    question: How do I delete a task?
  - id: fab5f8833c76cb64c8e82ec09416f467
    intent: Update a task
    question: How do I change a task's title or due date?
  - id: 2fe0bcdbe5941e2cfdc54a7c09b54200
    intent: List tasks
    question: Which tasks are assigned to a particular person?
  - id: 6558005d25c656d862228999ac70bcc2
    intent: Create a task
    question: How do I create a new task?
  phrasing_ops: 5
  slug: nutshell-tasks-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Sales territories used to scope ownership of Nutshell records. 1 operation(s) across 1 path(s).
  name: Nutshell Territories API
  phrasing_intents:
  - id: cf95ba52f86fef3511b456449ca9f9a9
    intent: List territories
    question: Which territories are set up in my CRM?
  phrasing_ops: 1
  slug: nutshell-territories-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: Nutshell users in the instance. 2 operation(s) across 2 path(s).
  name: Nutshell Users API
  phrasing_intents:
  - id: d3997a48c80629bf9a63637c4fde9aab
    intent: List users
    question: Who are the users in my account?
  - id: 69176b892afb5ae1c99520250d4bd331
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 2
  slug: nutshell-users-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: The Accounts (Companies) API from Nutshell — 10 operation(s) for accounts (companies).
  name: Nutshell Accounts (Companies) API
  phrasing_intents:
  - id: e011fe1a74d2ca75e6294040b98423f1
    intent: Get a company account
    question: How do I look up a company account by its ID?
  - id: 2ab29d8b08add12de00c9075a1dc934f
    intent: Delete a company account
    question: How do I delete a company account?
  - id: 48bf7b1de74805c35713fb7b3a9f1e52
    intent: Update a company account
    question: How do I change the name or description of a company account?
  - id: 31ef0f539b00b82d394f351491b80103
    intent: Get custom field values for a company
    question: What custom field values are set on a company account?
  - id: 09c7340848e47c8b7727d7e316702d3d
    intent: List custom fields on company accounts
    question: What custom fields are defined for company accounts?
  - id: aa09106535968abeb7ea879a5774eec7
    intent: Create a custom field on company accounts
    question: How do I add a custom field to company accounts?
  - id: fea99eec1a11b79a75fd3c6092ea1c95
    intent: List company accounts as list items
    question: Can I get every company account as a list item with filtering fields?
  - id: ee7a9535ab7ae30da91d6d9cebe2ed85
    intent: List company accounts
    question: How do I list all company accounts in my instance?
  phrasing_ops: 13
  slug: nutshell-accounts-companies-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: The Contacts (People) API from Nutshell — 8 operation(s) for contacts (people).
  name: Nutshell Contacts (People) API
  phrasing_intents:
  - id: 8a291bf9a1a7e4a7fd1ca0cabfdaa8a7
    intent: Get a contact
    question: How do I look up a person contact by ID?
  - id: 2b3d155b2889d34aa67235e67aa91d3f
    intent: Delete a contact
    question: How do I delete a person contact?
  - id: cb995ae09d7e0e99e91b122bcc9358ed
    intent: Update a contact
    question: How do I change a person's name or description?
  - id: 66abde512928a58ff9e3d7fac51a236e
    intent: Get a contact's custom fields
    question: What custom fields are set on a person contact?
  - id: 6f66fdf709475681e4e16528980ec105
    intent: List custom fields available to contacts
    question: Which custom fields can I apply to contacts?
  - id: e156619e0c6caae9203e0c505a33bcad
    intent: Create a custom field for contacts
    question: How do I add a custom field to contacts?
  - id: cde301caba6b033521a71e6bed772a58
    intent: Find contacts by email or search term
    question: How do I find a contact by email address?
  - id: 376a09558c05d3d4d273459f15a57326
    intent: Create a contact
    question: How do I add a new person contact?
  phrasing_ops: 11
  slug: nutshell-contacts-people-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: The Events (Timeline) API from Nutshell — 2 operation(s) for events (timeline).
  name: Nutshell Events (Timeline) API
  phrasing_intents:
  - id: 975fac2bed2a6a346717a88cfcdb9324
    intent: List change events
    question: What has changed across my account recently?
  - id: eade9331abb11f33feaeb9e9d8ae89a7
    intent: List deleted entities
    question: Which records were deleted from my account?
  phrasing_ops: 2
  slug: nutshell-events-timeline-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: The Filter API from Nutshell — 1 operation(s) for filter.
  name: Nutshell Filter API
  phrasing_intents:
  - id: 9bbf17f9beb5e7eebe638a634e861945
    intent: List saved filters
    question: Which saved filters have I saved?
  phrasing_ops: 1
  slug: nutshell-filter-api
- baseURL: https://app.nutshell.com/rest
  baseurl_source: declared
  description: The Stagesets (Pipelines) API from Nutshell — 3 operation(s) for stagesets (pipelines).
  name: Nutshell Stagesets (Pipelines) API
  phrasing_intents:
  - id: 14af5dd687ab31f65e5af1a2b1fa5527
    intent: List the stages of a pipeline
    question: What stages make up a pipeline?
  - id: 7e925de7233253ea915fdf486fb23321
    intent: List pipelines (stagesets)
    question: Which pipelines can leads be assigned to?
  - id: add7f9ef66629fa4ccee5dcc0479795b
    intent: Export lead movements through a pipeline
    question: Can I export how leads moved through a pipeline?
  phrasing_ops: 3
  slug: nutshell-stagesets-pipelines-api
- baseURL: https://app.nutshell.com/api/v1/json
  baseurl_source: declared
  description: ProductCategories
  name: Nutshell Product Categories API
  phrasing_intents:
  - id: 717f48307abd255776158e66cbbe8656
    intent: List product categories
    question: What product categories are set up for organizing products?
  - id: 6b6ddd29d78bb86bfa27c73614f601ff
    intent: Create a product category
    question: How do I group products into a new category?
  - id: e35b57d17d5dad46410b632e6e4a539d
    intent: Get a product category
    question: Can I look up one product category by ID?
  phrasing_ops: 3
  slug: nutshell-product-categories-api
artifact_total: 67
asyncapis:
- description: ''
  name: Nutshell Webhooks
  slug: nutshell-webhooks
collections:
- collection_type: open
  name: Nutshell Accounts (Companies) API
  slug: open-nutshell-accounts-api
- collection_type: open
  name: Nutshell Activities API
  slug: open-nutshell-activities-api
- collection_type: open
  name: Nutshell Audiences API
  slug: open-nutshell-audiences-api
- collection_type: open
  name: Nutshell Competitors API
  slug: open-nutshell-competitors-api
- collection_type: open
  name: Nutshell Contacts (People) API
  slug: open-nutshell-contacts-api
- collection_type: open
  name: Nutshell Editions API
  slug: open-nutshell-editions-api
- collection_type: open
  name: Nutshell Emails API
  slug: open-nutshell-emails-api
- collection_type: open
  name: Nutshell Events (Timeline) API
  slug: open-nutshell-events-api
- collection_type: open
  name: Nutshell Filter API
  slug: open-nutshell-filters-api
- collection_type: open
  name: Nutshell Forms API
  slug: open-nutshell-forms-api
- collection_type: open
  name: Nutshell Industries API
  slug: open-nutshell-industries-api
- collection_type: open
  name: Nutshell Invoices API
  slug: open-nutshell-invoices-api
- collection_type: open
  name: Nutshell Leads API
  slug: open-nutshell-leads-api
- collection_type: open
  name: Nutshell Markets API
  slug: open-nutshell-markets-api
- collection_type: open
  name: Nutshell Notes API
  slug: open-nutshell-notes-api
- collection_type: open
  name: Nutshell Stagesets (Pipelines) API
  slug: open-nutshell-pipelines-api
- collection_type: open
  name: Nutshell ProductCategories API
  slug: open-nutshell-product-categories-api
- collection_type: open
  name: Nutshell Products API
  slug: open-nutshell-products-api
- collection_type: open
  name: Nutshell Quotes API
  slug: open-nutshell-quotes-api
- collection_type: open
  name: Nutshell Sources API
  slug: open-nutshell-sources-api
- collection_type: open
  name: Nutshell Tags API
  slug: open-nutshell-tags-api
- collection_type: open
  name: Nutshell Tasks API
  slug: open-nutshell-tasks-api
- collection_type: open
  name: Nutshell Territories API
  slug: open-nutshell-territories-api
- collection_type: open
  name: Nutshell Users API
  slug: open-nutshell-users-api
common:
- group: other
  href: https://artifacts.apis.io/nutshell/capabilities/nutshell-capability-edges.yml
  title: Nutshell Business Capability Map
  type: CapabilityMap
  url: capabilities/nutshell-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nutshell/overlays/nutshell-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nutshell-accounts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nutshell/overlays/nutshell-contacts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nutshell-contacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nutshell/overlays/nutshell-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nutshell-events-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nutshell/overlays/nutshell-filters-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nutshell-filters-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nutshell/overlays/nutshell-pipelines-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nutshell-pipelines-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nutshell/overlays/nutshell-product-categories-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nutshell-product-categories-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.nutshell.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.nutshell.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.nutshell.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.nutshell.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.nutshell.com/docs/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://developers.nutshell.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.nutshell.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.nutshell.com
- group: company
  title: ''
  type: Blog
  url: https://www.nutshell.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nutshell.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nutshellcrm
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nutshell.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.nutshell.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.nutshell.com/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutshell.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutshell.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nutshell-llc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nutshell.com
- group: design
  title: ''
  type: Webhooks
  url: https://developers.nutshell.com/docs/working-with-webhooks
- group: auth
  title: ''
  type: Compliance
  url: https://www.nutshell.com/security
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.nutshell.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/nutshell/llms/nutshell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nutshell-llms.txt
- group: agent
  href: https://artifacts.apis.io/nutshell/agentic-access/nutshell-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nutshell-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nutshell/authentication/nutshell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nutshell-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nutshell/scopes/nutshell-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nutshell-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nutshell/security/nutshell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutshell-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nutshell/security/nutshell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nutshell-trust-center.yml
- group: build
  href: https://artifacts.apis.io/nutshell/packages/nutshell-packages.yml
  title: ''
  type: Packages
  url: packages/nutshell-packages.yml
- group: build
  href: https://artifacts.apis.io/nutshell/packages/nutshell-packages.yml
  title: ''
  type: SDKs
  url: packages/nutshell-packages.yml
- group: agent
  href: https://artifacts.apis.io/nutshell/well-known/nutshell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nutshell-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nutshell/mcp/nutshell-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nutshell-mcp.yml
- group: build
  href: https://artifacts.apis.io/nutshell/mcp/nutshell-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nutshell-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/nutshell/conformance/nutshell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nutshell-conformance.yml
- group: design
  href: https://artifacts.apis.io/nutshell/errors/nutshell-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nutshell-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nutshell/lifecycle/nutshell-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nutshell-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nutshell/conventions/nutshell-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nutshell-conventions.yml
- group: design
  href: https://artifacts.apis.io/nutshell/data-model/nutshell-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nutshell-data-model.yml
- group: start
  href: https://artifacts.apis.io/nutshell/sandbox/nutshell-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nutshell-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/nutshell/changelog/nutshell-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nutshell-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/nutshell/plans/nutshell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nutshell-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nutshell/rate-limits/nutshell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nutshell-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nutshell/asyncapi/nutshell-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nutshell-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/nutshell/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nutshell/terms/nutshell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nutshell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nutshell/privacy/nutshell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nutshell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nutshell/compliance/nutshell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nutshell-compliance.yml
- group: other
  href: https://artifacts.apis.io/nutshell/eligibility/nutshell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nutshell-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nutshell/ai-preferences/nutshell-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nutshell-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nutshell/data-license/nutshell-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nutshell-data-license.yml
created: '2026-05-11'
description: Nutshell is a CRM and email-marketing platform for small and mid-sized B2B sales teams, combining pipeline management, contact and company records, activity tracking, reporting, sales automation and built-in outbound email campaigns in one workspace with mobile and desktop clients. For developers Nutshell publishes a documented REST API of 112 operations across 24 resource families at app.nutshell.com/rest, an authenticated GraphQL endpoint, a legacy JSON-RPC API kept alive for existing integrations, an outbound webhook firehose, read-only SQL access on the Enterprise plan, and a remote, OAuth-protected MCP server at app.nutshell.com/mcp that exposes read-only CRM context to AI assistants.
finops:
- has_sources: true
  method: derived
  name: Nutshell Finops
  primary_unit: user
  service_category: ''
  slug: nutshell-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nutshell.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.nutshell.com over streamable HTTP requiring OAuth.
  name: Nutshell MCP server
  slug: nutshell-mcp-server
modified: '2026-08-13'
name: Nutshell
nav: Providers
network: true
overview: 'Nutshell publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Activities API, Audiences API, Competitors API, and 23 more. Tagged areas include CRM, Sales, Pipeline Management, Email Marketing, and Contact Management.


  The Nutshell catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nutshell''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, pricing, and 49 more developer resources.'
plans:
- name: Nutshell Plans Pricing
  plan_count: 11
  slug: nutshell-plans-pricing
- name: Nutshell Price Estimates
  plan_count: 0
  slug: nutshell-price-estimates
random_paper: 39
rate_limits:
- limit_count: 0
  name: Nutshell Rate Limits
  slug: nutshell-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Nutshell API Rules
  rule_count: 49
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 11
  slug: nutshell-rules
scopes:
- name: Nutshell Scopes
  scope_count: 2
  slug: nutshell-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 68.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.18
  coverage:
    artifact_dirs: 42
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 61.4
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 36.9
  previous_composite: 68.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nutshell/nutshell-2026-06-20T190536.png
security:
- kind: authentication
  name: Nutshell Authentication
  slug: nutshell-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Nutshell Domain Security
  slug: nutshell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nutshell Trust Center
  slug: nutshell-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: nutshell-advance-lead-through-pipeline
  slug: nutshell-advance-lead-through-pipeline
  url: https://artifacts.apis.io/nutshell/skills/nutshell-advance-lead-through-pipeline.md
- name: nutshell-capture-inbound-lead
  slug: nutshell-capture-inbound-lead
  url: https://artifacts.apis.io/nutshell/skills/nutshell-capture-inbound-lead.md
- name: nutshell-price-a-lead-with-products
  slug: nutshell-price-a-lead-with-products
  url: https://artifacts.apis.io/nutshell/skills/nutshell-price-a-lead-with-products.md
- name: nutshell-quote-to-invoice
  slug: nutshell-quote-to-invoice
  url: https://artifacts.apis.io/nutshell/skills/nutshell-quote-to-invoice.md
- name: nutshell-sync-crm-changes
  slug: nutshell-sync-crm-changes
  url: https://artifacts.apis.io/nutshell/skills/nutshell-sync-crm-changes.md
slug: nutshell
tags:
- CRM
- Sales
- Pipeline Management
- Email Marketing
- Contact Management
- Sales Automation
- Lead Management
- Marketing Automation
- MCP
- B2B
website: https://www.nutshell.com
---
