---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Street.co.uk Agentic Access
  operation_count: 94
  slug: street-co-agentic-access
  summary_line: 94 operations · 19 acting
api_count: 3
apis:
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Activity endpoints for this API.
  name: Street.co.uk Activity API
  phrasing_intents:
  - id: post-activity
    intent: Log an activity against an entity
    question: How do I record a note against a property or contact?
  phrasing_ops: 1
  slug: street-co-activity-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Applicants endpoints for this API.
  name: Street.co.uk Applicants API
  phrasing_intents:
  - id: get-lettings-applicants
    intent: List lettings applicants
    question: Which lettings applicants are looking for a property in a given area?
  - id: get-lettings-applicants-applicantId
    intent: Get a lettings applicant
    question: What details are held on one lettings applicant?
  - id: get-sales-applicants
    intent: List property applicants
    question: Which applicants are looking to buy a house in Bristol?
  - id: get-sales-applicants-applicantId
    intent: Get a sales applicant
    question: What is a buyer's financial position and lead rating?
  phrasing_ops: 4
  slug: street-co-applicants-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Area endpoints for this API.
  name: Street.co.uk Areas API
  phrasing_intents:
  - id: get-areas
    intent: List areas
    question: Which areas are set up in Street?
  phrasing_ops: 1
  slug: street-co-areas-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Branches endpoints for this API.
  name: Street.co.uk Branches API
  phrasing_intents:
  - id: get-branches
    intent: List estate agency branches
    question: Which estate agency branches are open?
  - id: get-branch
    intent: Get one estate agency branch
    question: What are the details of a single estate agency branch?
  phrasing_ops: 2
  slug: street-co-branches-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Brands endpoints for this API.
  name: Street.co.uk Brands API
  phrasing_intents:
  - id: get-brands
    intent: List estate brands
    question: Which estate agencies are set up in Street?
  - id: get-brand
    intent: Get an estate brand
    question: How do I look up one estate agency by ID?
  phrasing_ops: 2
  slug: street-co-brands-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Companies endpoints for this API.
  name: Street.co.uk Companies API
  phrasing_intents:
  - id: get-companies
    intent: List companies
    question: Which letting and estate agencies are in my account?
  - id: get-companies-companyId
    intent: Get a company
    question: How do I look up one letting agency by UUID?
  phrasing_ops: 2
  slug: street-co-companies-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Documents endpoints for this API.
  name: Street.co.uk Documents API
  phrasing_intents:
  - id: post-documents
    intent: Attach a document to an entity
    question: How do I attach a PDF to a property listing?
  phrasing_ops: 1
  slug: street-co-documents-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: E-Sign Documents endpoints for this API.
  name: Street.co.uk E-Sign Documents API
  phrasing_intents:
  - id: get-esign-documents-esign-document-id
    intent: Get an e-sign document
    question: Can I fetch an e-signature document by its UUID?
  phrasing_ops: 1
  slug: street-co-e-sign-documents-api
- baseURL: https://api.spectre.uk.com/v1
  baseurl_source: contract
  description: The Email API from Street.co.uk — 2 operation(s) for email.
  name: Street.co.uk Email API
  phrasing_intents:
  - id: post-email-contacts
    intent: Create an email contact
    question: How do I add a new subscriber to my email list?
  - id: get-email-segments
    intent: List email segments
    question: Which segments exist in my email list?
  - id: post-email-segments
    intent: Create an uploaded segment
    question: How do I create a segment for a list of contacts I upload?
  phrasing_ops: 3
  slug: street-co-email-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Enquiries endpoints for this API.
  name: Street.co.uk Enquiries API
  phrasing_intents:
  - id: get-enquiries
    intent: List property enquiries
    question: How do I see all enquiries received for a branch?
  - id: post-enquiries
    intent: Create a property enquiry
    question: How do I record a new enquiry from a prospective buyer?
  - id: get-enquiries-enquiryId
    intent: Get a single property enquiry
    question: How do I look up one enquiry by its ID?
  phrasing_ops: 3
  slug: street-co-enquiries-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Follow Ups endpoints for this API.
  name: Street.co.uk Follow Ups API
  phrasing_intents:
  - id: get-follow-ups
    intent: List follow-up tasks
    question: What follow-up tasks are waiting on a property or client?
  - id: post-follow-ups
    intent: Log a follow-up task
    question: How do I log a follow-up for a property or client?
  phrasing_ops: 2
  slug: street-co-follow-ups-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Image endpoints for this API.
  name: Street.co.uk Images API
  phrasing_intents:
  - id: patch-photos-propertyId-imageId
    intent: Update a photo's details
    question: How do I change the details of a photo on a property?
  - id: delete-photos-propertyId-imageId
    intent: Delete a photo from a property
    question: How do I remove a photo from a property?
  - id: delete-floorplans-propertyId-imageId
    intent: Delete a floorplan from a property
    question: How do I remove a floorplan from a property?
  phrasing_ops: 3
  slug: street-co-images-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Inspections endpoints for this API.
  name: Street.co.uk Inspections API
  phrasing_intents:
  - id: get-inspections
    intent: List property inspections
    question: Which property inspections are due this week?
  - id: get-inspections-inspection_id
    intent: Get a property inspection
    question: What are the details of one inspection?
  phrasing_ops: 2
  slug: street-co-inspections-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Interested Applicants endpoints for this API.
  name: Street.co.uk Interested Applicants API
  phrasing_intents:
  - id: get-interested-applicants
    intent: List interested applicants
    question: Which applicants have shown interest in a property?
  - id: get-interested-applicants-interested_applicant_id
    intent: Get an interested applicant
    question: What details are on file for one interested applicant?
  phrasing_ops: 2
  slug: street-co-interested-applicants-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Invoices endpoints for this API.
  name: Street.co.uk Invoices API
  phrasing_intents:
  - id: get-invoices
    intent: List invoices
    question: Which invoices are still unpaid?
  - id: get-invoices-invoice_id
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: patch-invoices-invoiceId
    intent: Mark an invoice as paid
    question: How do I mark an invoice as paid?
  phrasing_ops: 3
  slug: street-co-invoices-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Landlords endpoints for this API.
  name: Street.co.uk Landlords API
  phrasing_intents:
  - id: get-landlords
    intent: List landlords
    question: Which landlords have properties that are currently let?
  - id: get-landlords-landlordId
    intent: Get a landlord
    question: How do I look up one landlord by ID?
  phrasing_ops: 2
  slug: street-co-landlords-api
- baseURL: https://street.co.uk/api/property-feed/v1
  baseurl_source: contract
  description: These are the lettings specific API Endpoints.
  name: Street.co.uk Lettings API
  phrasing_intents:
  - id: get-lettings-search
    intent: Search lettings properties
    question: How do I find lettings properties in a postcode area?
  phrasing_ops: 1
  slug: street-co-lettings-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Lettings Application endpoints for this API.
  name: Street.co.uk Lettings Applications API
  phrasing_intents:
  - id: get-lettings-applications-application_id
    intent: Get a lettings application
    question: How do I look up one lettings application by its ID?
  phrasing_ops: 1
  slug: street-co-lettings-applications-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Lettings Instruction endpoints for this API.
  name: Street.co.uk Lettings Instructions API
  phrasing_intents:
  - id: get-lettings-instructions
    intent: List lettings instructions
    question: Which lettings instructions have been created in the last month?
  - id: get-lettings-instructions-lettingsInstructionId
    intent: Get a lettings instruction
    question: What are the details of one lettings instruction?
  phrasing_ops: 2
  slug: street-co-lettings-instructions-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Lettings Offers endpoints for this API.
  name: Street.co.uk Lettings Offers API
  phrasing_intents:
  - id: get-lettings-offers
    intent: List lettings offers
    question: Which lettings offers are on the books for a branch?
  - id: get-lettings-offers-lettingsOfferId
    intent: Get a lettings offer
    question: What are the details of one lettings offer?
  phrasing_ops: 2
  slug: street-co-lettings-offers-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Maintenance Jobs endpoints for this API.
  name: Street.co.uk Maintenance Jobs API
  phrasing_intents:
  - id: get-maintenance-jobs
    intent: List maintenance jobs
    question: What maintenance jobs are awaiting instruction or quote?
  - id: get-maintenance-job
    intent: Get a maintenance job
    question: How do I look up one maintenance job by its UUID?
  phrasing_ops: 2
  slug: street-co-maintenance-jobs-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Maintenance Request endpoints for this API.
  name: Street.co.uk Maintenance Requests API
  phrasing_intents:
  - id: post-maintenance-requests
    intent: Submit a new maintenance request
    question: How do I report a leaking pipe or broken heater to the estate?
  phrasing_ops: 1
  slug: street-co-maintenance-requests-api
- baseURL: https://street.co.uk/api/property-feed/v1
  baseurl_source: contract
  description: These are specific API Endpoints for retrieving meta information such as Areas or Features.
  name: Street.co.uk Meta API
  phrasing_intents:
  - id: get-areas
    intent: List areas available for property search
    question: Which areas can I search properties in?
  - id: get-features
    intent: List property features for search filters
    question: What property features can I filter by on my website?
  phrasing_ops: 2
  slug: street-co-meta-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Move Outs endpoints for this API.
  name: Street.co.uk Move Outs API
  phrasing_intents:
  - id: get-move-outs
    intent: List move-out requests
    question: Which move-out requests have been submitted?
  - id: get-moveOuts-MoveOutId
    intent: Get a move-out request
    question: How do I look up one move-out request by its UUID?
  phrasing_ops: 2
  slug: street-co-move-outs-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Notes endpoints for this API.
  name: Street.co.uk Notes API
  phrasing_intents:
  - id: post-notes
    intent: Create a note on an entity
    question: How do I add a note to a property or contact?
  phrasing_ops: 1
  slug: street-co-notes-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: People endpoints for this API.
  name: Street.co.uk People API
  phrasing_intents:
  - id: get-people
    intent: List people
    question: How do I find people who live at a certain address?
  - id: get-people-personId
    intent: Get a person
    question: How do I look up one person by ID?
  - id: patch-people-personId
    intent: Update a person
    question: How do I change a person's name or address?
  phrasing_ops: 3
  slug: street-co-people-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Photo and Measure endpoints for this API.
  name: Street.co.uk Photos and Measures API
  phrasing_intents:
  - id: get-photo-and-measures
    intent: List photo and measure bookings
    question: Which photo and measure bookings have been taken for a property?
  - id: get-photo-and-measures-photoAndMeasureId
    intent: Get a photo and measure booking
    question: What details are stored for one photo and measure booking?
  phrasing_ops: 2
  slug: street-co-photos-and-measures-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Portal Listings endpoints for this API.
  name: Street.co.uk Portal Listings API
  phrasing_intents:
  - id: get-portal-listings-listing-id
    intent: Get a portal listing by ID
    question: How do I look up a listing on the estate portal by its external ID?
  phrasing_ops: 1
  slug: street-co-portal-listings-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Properties endpoints for this API.
  name: Street.co.uk Properties API
  phrasing_intents:
  - id: get-properties
    intent: List properties
    question: Which lettings properties are priced under £200,000 in Manchester?
  - id: get-properties-propertyId
    intent: Get a property
    question: What details are stored for a single property?
  - id: patch-properties-propertyId
    intent: Update a property's description
    question: How do I correct the description of a property record?
  - id: post-key-features-property-id
    intent: Set a property's key features
    question: How do I add or update the key features of a property?
  - id: delete-key-features-property-features
    intent: Delete a property key feature
    question: How do I remove a single key feature from a property?
  - id: get-propertyId
    intent: Retrieve a property by UUID
    question: What does the legacy property lookup by UUID return?
  phrasing_ops: 6
  slug: street-co-properties-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Property Key endpoints for this API.
  name: Street.co.uk Property Keys API
  phrasing_intents:
  - id: get-property-keys
    intent: List property keys
    question: Which property keys have been deleted?
  - id: get-single-property-key
    intent: Get a property key
    question: How do I look up one property key by UUID?
  phrasing_ops: 2
  slug: street-co-property-keys-api
- baseURL: https://api.spectre.uk.com/v1
  baseurl_source: contract
  description: All endpoints for Spectre Property Reports
  name: Street.co.uk Property Reports API
  phrasing_intents:
  - id: get-property-reports-user
    intent: Get the current user
    question: Which user is my API token authenticated as?
  - id: get-property-reports-reports
    intent: List my property reports
    question: What property reports have I created?
  - id: post-property-reports-reports
    intent: Create a property report
    question: How do I generate a new property report from a template?
  - id: get-property-reports-report
    intent: Get one property report
    question: How do I fetch a single property report by its ID?
  - id: get-property-reports-leads
    intent: List my leads
    question: Which leads have I collected?
  - id: post-property-reports-leads
    intent: Add a lead to a report
    question: How do I add a new lead to a property report?
  phrasing_ops: 6
  slug: street-co-property-reports-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Questionnaire Response endpoints for this API.
  name: Street.co.uk Questionnaire Responses API
  phrasing_intents:
  - id: get-questionnaire-responses-questionnaireResponseId
    intent: Get a questionnaire response
    question: How do I see the answers a buyer gave on a questionnaire?
  phrasing_ops: 1
  slug: street-co-questionnaire-responses-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Sales endpoints for this API.
  name: Street.co.uk Sales API
  phrasing_intents:
  - id: get-sales
    intent: List sales across branches
    question: How do I list all sales across every branch in my account?
  - id: get-sales-saleId
    intent: Get one sale
    question: How do I look up a single sale by its ID?
  - id: get-sales-search
    intent: Search sales properties
    question: How do I find properties for sale in a given postcode area?
  phrasing_ops: 3
  slug: street-co-sales-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Sales Instructions endpoints for this API.
  name: Street.co.uk Sales Instructions API
  phrasing_intents:
  - id: get-sales-instructions
    intent: List sales instructions
    question: Which sales instructions have been created or updated recently?
  - id: get-sales-instructions-salesInstructionId
    intent: Get a sales instruction
    question: What details are on one sales instruction?
  phrasing_ops: 2
  slug: street-co-sales-instructions-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Sales Offers endpoints for this API.
  name: Street.co.uk Sales Offers API
  phrasing_intents:
  - id: get-sales-offers
    intent: List sales offers
    question: What sales offers are on the market right now?
  - id: get-sales-offers-salesOfferId
    intent: Get a sales offer
    question: What are the details of one sales offer?
  phrasing_ops: 2
  slug: street-co-sales-offers-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Solicitors endpoints for this API.
  name: Street.co.uk Solicitors API
  phrasing_intents:
  - id: get-solicitors
    intent: List solicitors
    question: Which solicitors are on the platform?
  - id: get-solicitors-solicitorID
    intent: Get a solicitor
    question: How do I look up one solicitor by UUID?
  phrasing_ops: 2
  slug: street-co-solicitors-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Tasks endpoints for this API.
  name: Street.co.uk Tasks API
  phrasing_intents:
  - id: get-todos
    intent: List follow-up tasks
    question: What follow-up tasks are waiting on a property or branch?
  - id: post-todos
    intent: Create a todo task
    question: How do I create a new todo task, like a follow-up or check?
  - id: get-todo-types
    intent: List task types
    question: What todo task types exist, network and global?
  - id: get-todo-types-todoTypeID
    intent: Get a task type
    question: What does a specific task type cover?
  phrasing_ops: 4
  slug: street-co-tasks-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Tenancies endpoints for this API.
  name: Street.co.uk Tenancies API
  phrasing_intents:
  - id: get-tenancies
    intent: List tenancies
    question: Which tenancies are currently active?
  - id: get-tenancies-tenancy_id
    intent: Get a tenancy
    question: What are the details of one tenancy?
  phrasing_ops: 2
  slug: street-co-tenancies-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Tenants endpoints for this API.
  name: Street.co.uk Tenants API
  phrasing_intents:
  - id: get-tenants
    intent: List tenants
    question: Which tenants are on a given property?
  - id: get-tenants-tenantId
    intent: Get a tenant
    question: How do I look up one tenant by UUID?
  phrasing_ops: 2
  slug: street-co-tenants-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Users endpoints for this API.
  name: Street.co.uk Users API
  phrasing_intents:
  - id: get-users
    intent: List users
    question: How do I list all users in a branch?
  - id: get-users-userId
    intent: Get a user
    question: How do I look up one user by UUID?
  phrasing_ops: 2
  slug: street-co-users-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Valuations endpoints for this API.
  name: Street.co.uk Valuations API
  phrasing_intents:
  - id: get-valuations
    intent: List property valuations
    question: Which property valuations have been booked in a branch?
  - id: get-valuations-valuationId
    intent: Get one property valuation
    question: How do I look up a single property valuation by its ID?
  phrasing_ops: 2
  slug: street-co-valuations-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Vendors endpoints for this API.
  name: Street.co.uk Vendors API
  phrasing_intents:
  - id: get-vendors
    intent: List estate agents
    question: Which estate agents have properties that are still for sale?
  - id: get-vendors-vendorId
    intent: Get one estate agent
    question: How do I look up a single estate agent by UUID?
  phrasing_ops: 2
  slug: street-co-vendors-api
- baseURL: https://street.co.uk/open-api/v1
  baseurl_source: declared
  description: Viewings endpoints for this API.
  name: Street.co.uk Viewings API
  phrasing_intents:
  - id: get-viewings
    intent: List viewings
    question: Which viewings have been booked at a branch?
  - id: get-viewings-viewingId
    intent: Get a viewing
    question: What are the details of one viewing?
  phrasing_ops: 2
  slug: street-co-viewings-api
artifact_total: 60
asyncapis:
- description: ''
  name: Street Co Webhooks
  slug: street-co-webhooks
collections:
- collection_type: open
  name: Street Open API
  slug: open-street-co-open-api
- collection_type: open
  name: Property Feed
  slug: open-street-co-property-feed-api
- collection_type: open
  name: Spectre API
  slug: open-street-co-spectre-api
common:
- group: commercial
  href: https://artifacts.apis.io/street-co/plans/street-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/street-co-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/street-co/capabilities/street-co-capability-edges.yml
  title: Street.co.uk Business Capability Map
  type: CapabilityMap
  url: capabilities/street-co-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/street-co/security/street-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/street-co-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/street-co/agentic-access/street-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/street-co-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/street-co/authentication/street-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/street-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/street-co/conventions/street-co-conventions.yml
  title: JSON:API conventions — envelope, pagination, includes, filtering, versioning
  type: Conventions
  url: conventions/street-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/street-co/errors/street-co-problem-types.yml
  title: JSON:API error catalog (not RFC 9457)
  type: ErrorCatalog
  url: errors/street-co-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/street-co/rate-limits/street-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/street-co-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/street-co/lifecycle/street-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/street-co-lifecycle.yml
- group: operate
  title: Deprecations announced with named replacements on the Open API updates page (no formal sunset policy)
  type: Deprecation
  url: https://developers.street.co.uk/docs/street-open-api/updates/open-api-updates
- group: operate
  href: https://artifacts.apis.io/street-co/changelog/street-co-changelog.yml
  title: Structured changelog captured from both dated updates pages
  type: ChangeLog
  url: changelog/street-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/street-co/conformance/street-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/street-co-conformance.yml
- group: design
  href: https://artifacts.apis.io/street-co/data-model/street-co-data-model.yml
  title: 46 JSON:API entities, 154 relationships derived from the Street Open API
  type: DataModel
  url: data-model/street-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/street-co/asyncapi/street-co-webhooks.yml
  title: 19 named webhook events recovered from the Open API updates page (no AsyncAPI published)
  type: Webhooks
  url: asyncapi/street-co-webhooks.yml
- group: start
  href: https://artifacts.apis.io/street-co/sandbox/street-co-sandbox.yml
  title: Staging environments and token-request process
  type: Sandbox
  url: sandbox/street-co-sandbox.yml
- group: build
  href: https://artifacts.apis.io/street-co/packages/street-co-packages.yml
  title: No first-party SDKs; provider-recommended JSON:API client libraries
  type: Packages
  url: packages/street-co-packages.yml
- group: agent
  href: https://artifacts.apis.io/street-co/well-known/street-co-well-known.yml
  title: /.well-known/ probe results (no discovery surface published)
  type: WellKnown
  url: well-known/street-co-well-known.yml
- group: agent
  href: https://artifacts.apis.io/street-co/mcp/street-co-mcp.yml
  title: Candidate MCP tool surface derived from the three OpenAPIs (Street publishes no MCP server)
  type: X-MCPServerCandidate
  url: mcp/street-co-mcp.yml
- group: build
  href: https://artifacts.apis.io/street-co/mcp/street-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/street-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/street-co/skills/_index.yml
  title: Agent Skills index
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/street-co/skills/street-co-sync-property-portfolio.md
  title: Sync an agency's property portfolio from Street
  type: AgentSkill
  url: skills/street-co-sync-property-portfolio.md
- group: agent
  href: https://artifacts.apis.io/street-co/skills/street-co-capture-enquiry-and-follow-up.md
  title: Capture a lead into Street and schedule the follow-up
  type: AgentSkill
  url: skills/street-co-capture-enquiry-and-follow-up.md
- group: agent
  href: https://artifacts.apis.io/street-co/skills/street-co-power-website-property-search.md
  title: Power an agency website property search with the Street Property Feed
  type: AgentSkill
  url: skills/street-co-power-website-property-search.md
- group: agent
  href: https://artifacts.apis.io/street-co/skills/street-co-tenancy-and-maintenance.md
  title: Read tenancies and raise a maintenance request
  type: AgentSkill
  url: skills/street-co-tenancy-and-maintenance.md
- group: agent
  href: https://artifacts.apis.io/street-co/skills/street-co-invoice-reconciliation.md
  title: Reconcile Street invoices and mark them paid
  type: AgentSkill
  url: skills/street-co-invoice-reconciliation.md
- group: agent
  href: https://artifacts.apis.io/street-co/skills/street-co-spectre-property-report.md
  title: Generate a Spectre property report and collect its leads
  type: AgentSkill
  url: skills/street-co-spectre-property-report.md
- group: other
  href: https://artifacts.apis.io/street-co/overlays/street-co-open-api-overlay.yaml
  title: API Evangelist enhancements for the Street Open API
  type: Overlay
  url: overlays/street-co-open-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/street-co/overlays/street-co-property-feed-api-overlay.yaml
  title: API Evangelist enhancements for the Property Feed API
  type: Overlay
  url: overlays/street-co-property-feed-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/street-co/overlays/street-co-spectre-api-overlay.yaml
  title: API Evangelist enhancements for the Spectre API
  type: Overlay
  url: overlays/street-co-spectre-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/street-co/llms/street-co-llms.txt
  title: Generated llms.txt index of Street.co.uk APIs and artifacts
  type: LLMsTxt
  url: llms/street-co-llms.txt
- group: company
  title: ''
  type: Website
  url: https://street.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.street.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.street.co.uk/docs/street-open-api
- group: start
  title: Street Open API getting started — auth, environments, rate limits
  type: GettingStarted
  url: https://developers.street.co.uk/docs/street-open-api
- group: company
  title: ''
  type: Blog
  url: https://street.co.uk/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://street.co.uk/pricing
- group: build
  title: ''
  type: Integrations
  url: https://street.co.uk/integrations
- group: operate
  title: ''
  type: Support
  url: https://api-support.street.co.uk/
- group: operate
  title: Street.co.uk Help Centre
  type: HelpCenter
  url: https://intercom.help/streetcouk/en/
- group: start
  title: ''
  type: Login
  url: https://street.co.uk/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://street.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://street.co.uk/privacy
- group: operate
  title: API team contact (sandbox and rate-limit requests)
  type: Contact
  url: mailto:apis@street.co.uk
- group: agent
  title: Provider-published llms.txt (single link to the docs home)
  type: LLMsText
  url: https://developers.street.co.uk/llms.txt
- group: other
  href: https://artifacts.apis.io/street-co/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/street-co/terms/street-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/street-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/street-co/privacy/street-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/street-co-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/street-co/deprecation/street-co-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/street-co-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/street-co/eligibility/street-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/street-co-eligibility.yml
created: '2026-07-26'
description: 'Street.co.uk (Street Systems Limited, Manchester, England) is a UK estate agency CRM and property management platform for residential sales, lettings, property management and client accounting. In the United Kingdom there is no MLS and no RESO — residential listing distribution runs from agency CRM software out to the Rightmove and Zoopla portals — which places Street.co.uk at the agency system-of-record layer of the value chain, upstream of the portal duopoly and alongside Reapit, Alto and Apex27. Its API posture is unusually open for this sector: three OpenAPI 3.1 contracts (Street Open API, Property Feed, Spectre) are published unauthenticated on a public Scalar developer portal at developers.street.co.uk and can be downloaded as JSON or YAML by anyone. Access to the data behind them is not open — production bearer tokens are generated inside a paying agency''s Street account under Settings > Account Administration > Applications, and a non-customer developer must email
  apis@street.co.uk to be issued a sandbox token on the staging environment. Nothing RESO, no OData $metadata, and no open government data is published by Street.co.uk itself; the open UK property data layer sits with HM Land Registry and Ordnance Survey, not with the CRM vendors.'
finops:
- has_sources: true
  method: derived
  name: Street.co.uk Finops
  primary_unit: ''
  service_category: ''
  slug: street-co-finops
  template: true
image: https://street.co.uk/apple-touch-icon.png
layout: provider
modified: '2026-07-26'
name: Street.co.uk
nav: Providers
network: true
overview: 'Street.co.uk publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Activity API, Applicants API, Areas API, and 40 more. Tagged areas include Real Estate, United Kingdom, PropTech, CRM, and Property Listings.


  The Street.co.uk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Street.co.uk''s developer surface includes authentication, changelog, sandbox, documentation, getting-started guide, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: Street.co.uk Plans Pricing
  plan_count: 0
  slug: street-co-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Street.co.uk Rate Limits
  slug: street-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Street.co.uk API Rules
  rule_count: 61
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 20
  slug: street-co-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.36
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 64.3
    developer_ergonomics: 61.0
    discoverability: 78.6
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/street-co/street-co-2026-08-17T082136.png
security:
- kind: authentication
  name: Street.co.uk Authentication
  slug: street-co-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Street.co.uk Domain Security
  slug: street-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: Capture a lead into Street and schedule the follow-up
  slug: street-co-capture-enquiry-and-follow-up
  url: https://artifacts.apis.io/street-co/skills/street-co-capture-enquiry-and-follow-up.md
- name: Reconcile Street invoices and mark them paid
  slug: street-co-invoice-reconciliation
  url: https://artifacts.apis.io/street-co/skills/street-co-invoice-reconciliation.md
- name: Power an agency website property search with the Street Property Feed
  slug: street-co-power-website-property-search
  url: https://artifacts.apis.io/street-co/skills/street-co-power-website-property-search.md
- name: Generate a Spectre property report and collect its leads
  slug: street-co-spectre-property-report
  url: https://artifacts.apis.io/street-co/skills/street-co-spectre-property-report.md
- name: Sync an agency's property portfolio from Street
  slug: street-co-sync-property-portfolio
  url: https://artifacts.apis.io/street-co/skills/street-co-sync-property-portfolio.md
- name: Read tenancies and raise a maintenance request
  slug: street-co-tenancy-and-maintenance
  url: https://artifacts.apis.io/street-co/skills/street-co-tenancy-and-maintenance.md
slug: street-co
tags:
- Real Estate
- United Kingdom
- PropTech
- CRM
- Property Listings
- Property Management
- Rentals
- Lettings
- Estate Agency
- Valuation
- Conveyancing
website: https://street.co.uk/
---
