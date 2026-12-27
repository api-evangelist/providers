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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 2
  name: Capmo Agentic Access
  operation_count: 92
  slug: capmo-agentic-access
  summary_line: 92 operations · 52 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Organisation Companies API from Capmo — 2 operation(s) for organisation companies.
  name: Capmo Organisation Companies API
  phrasing_intents:
  - id: getOrganisationCompanies
    intent: List companies in the organisation contact book
    question: Which companies are in our organisation contact book?
  - id: createOrganisationCompany
    intent: Add a company to the organisation contact book
    question: How do I add a new company to our organisation contact book?
  - id: getOrganisationCompany
    intent: Get one organisation company
    question: What address and phone number does a specific organisation company have?
  - id: updateOrganisationCompany
    intent: Update an organisation company
    question: Can I change the phone number of an existing organisation company?
  - id: deleteOrganisationCompany
    intent: Delete an organisation company
    question: How do I remove a company from our organisation contact book?
  phrasing_ops: 5
  slug: capmo-organisation-companies-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Organisation Memberships API from Capmo — 2 operation(s) for organisation memberships.
  name: Capmo Organisation Memberships API
  phrasing_intents:
  - id: getOrganisationMemberships
    intent: List organisation memberships
    question: Who are the members of my organisation?
  - id: inviteOrganisationPerson
    intent: Invite a person to the organisation
    question: How do I add a contact book person to my organisation?
  - id: getOrganisationMembership
    intent: Get an organisation membership
    question: What role does a specific member have in the organisation?
  - id: updateOrganisationMembership
    intent: Change a member's role in the organisation
    question: Can I change a member's role after they join?
  - id: revokeOrganisationMembership
    intent: Revoke an organisation membership
    question: How do I remove someone from the organisation?
  phrasing_ops: 5
  slug: capmo-organisation-memberships-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Organisation People API from Capmo — 2 operation(s) for organisation people.
  name: Capmo Organisation People API
  phrasing_intents:
  - id: getOrganisationPeople
    intent: List organisation contact book people
    question: Who are the people in our organisation's contact book?
  - id: createOrganisationPerson
    intent: Add a person to the organisation contact book
    question: How do I add a new person to our organisation contact book?
  - id: getOrganisationPerson
    intent: Get one organisation contact book person
    question: What details are stored for a specific contact book person?
  - id: updateOrganisationPerson
    intent: Update an organisation contact book person
    question: Can I change a contact book person's phone number or position?
  - id: deleteOrganisationPerson
    intent: Delete an organisation contact book person
    question: How do I remove someone from our organisation contact book?
  phrasing_ops: 5
  slug: capmo-organisation-people-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Organisation Projects API from Capmo — 2 operation(s) for organisation projects.
  name: Capmo Organisation Projects API
  phrasing_intents:
  - id: getOrganisationProjects
    intent: List projects owned by my organisation
    question: Which projects does my organisation own?
  - id: joinOwnOrganisationProject
    intent: Join a project I own
    question: How do I join a project my organisation owns?
  - id: leaveOwnOrganisationProject
    intent: Leave a project I own
    question: How do I leave a project my organisation owns?
  phrasing_ops: 3
  slug: capmo-organisation-projects-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Other API from Capmo — 1 operation(s) for other.
  name: Capmo Other API
  phrasing_intents:
  - id: validate
    intent: Check that an API key is valid
    question: How do I test that my API key actually works?
  phrasing_ops: 1
  slug: capmo-other-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Change Orders API from Capmo — 3 operation(s) for project change orders.
  name: Capmo Project Change Orders API
  phrasing_intents:
  - id: getChangeOrdersPaginated
    intent: List a project's change orders
    question: Which change orders have been raised on a construction project?
  - id: createChangeOrder
    intent: Create a change order
    question: How do I raise a change order on a project?
  - id: getChangeOrderSteps
    intent: List change order workflow steps
    question: What workflow steps exist for change orders on a project?
  - id: getChangeOrder
    intent: Get a change order
    question: What cost, assignee and probability does a specific change order have?
  - id: updateChangeOrder
    intent: Update a change order
    question: Can I change the cost or assignee on an existing change order?
  - id: deleteChangeOrder
    intent: Delete a change order
    question: How do I remove a change order from a project?
  phrasing_ops: 6
  slug: capmo-project-change-orders-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Companies API from Capmo — 3 operation(s) for project companies.
  name: Capmo Project Companies API
  phrasing_intents:
  - id: getProjectCompanies
    intent: List a project's contact book companies
    question: Which companies are in my project's contact book?
  - id: createProjectCompany
    intent: Add a company to a project
    question: How do I add a new company to a project?
  - id: getProjectCompany
    intent: Get a project company
    question: What address and phone number does a project company have?
  - id: updateProjectCompany
    intent: Update a project company
    question: Can I change a company's phone number in a project?
  - id: deleteCompany
    intent: Remove a company from a project
    question: How do I remove a company from a project?
  - id: createProjectCompanyFromOrganisation
    intent: Add an organisation company to a project
    question: How do I add an organisation's contact book company to a project?
  phrasing_ops: 6
  slug: capmo-project-companies-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Documents API from Capmo — 4 operation(s) for project documents.
  name: Capmo Project Documents API
  phrasing_intents:
  - id: createProjectDocument
    intent: Upload a file to a project
    question: How do I upload a file to a project?
  - id: getProjectDocumentsPaginated
    intent: List a project's document files
    question: How do I list all the files in a project?
  - id: getProjectDocument
    intent: Get a project document file
    question: How do I fetch one file from a project?
  - id: renameDocument
    intent: Rename a project document file
    question: How do I rename a file in a project?
  - id: deleteProjectDocument
    intent: Delete a project document file
    question: How do I delete a file from a project?
  - id: getProjectDocumentFolders
    intent: List a project's document folders
    question: How do I list the folders in a project?
  - id: createProjectDocumentFolder
    intent: Create a folder in a project
    question: How do I create a folder inside a project?
  - id: getProjectDocumentFolder
    intent: Get a project document folder
    question: How do I fetch one folder from a project?
  phrasing_ops: 10
  slug: capmo-project-documents-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Memberships API from Capmo — 2 operation(s) for project memberships.
  name: Capmo Project Memberships API
  phrasing_intents:
  - id: getProjectMemberships
    intent: List members of a project
    question: Who are the members of a project?
  - id: inviteProjectPerson
    intent: Invite a person to a project
    question: How do I add a contact book person to a project?
  - id: getProjectMembership
    intent: Get one project membership
    question: What role and permission set does a specific project member have?
  - id: revokeProjectMembership
    intent: Revoke a project membership
    question: How do I remove someone from a project?
  phrasing_ops: 4
  slug: capmo-project-memberships-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project People API from Capmo — 3 operation(s) for project people.
  name: Capmo Project People API
  phrasing_intents:
  - id: getProjectPeople
    intent: List people in a project contact book
    question: Who are the people listed in my project contact book?
  - id: createProjectPerson
    intent: Add a person to a project contact book
    question: How do I add a new contact to my project's contact book?
  - id: getProjectPerson
    intent: Get one project contact book person
    question: What position and phone number does a specific project contact have?
  - id: updateProjectPerson
    intent: Update a project contact book person
    question: Can I change the phone number of a person already in my project contact book?
  - id: deleteProjectPerson
    intent: Delete a project contact book person
    question: How do I remove someone from my project contact book?
  - id: createProjectPersonFromOrganisation
    intent: Add an organisation contact to a project
    question: How do I add a person from my organisation contact book to a project?
  phrasing_ops: 6
  slug: capmo-project-people-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Permission Sets API from Capmo — 1 operation(s) for project permission sets.
  name: Capmo Project Permission Sets API
  phrasing_intents:
  - id: getProjectPermissionSets
    intent: List permission sets in a project
    question: Which permission sets are available in my project?
  phrasing_ops: 1
  slug: capmo-project-permission-sets-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Plans API from Capmo — 4 operation(s) for project plans.
  name: Capmo Project Plans API
  phrasing_intents:
  - id: getPlanFolders
    intent: List plan folders in a project
    question: What folders contain the plans in a project?
  - id: createPlanFolder
    intent: Create a plan folder
    question: How do I create a folder to organize plans?
  - id: updatePlanFolder
    intent: Rename a plan folder
    question: Can I rename an existing plan folder?
  - id: deletePlanFolder
    intent: Delete a plan folder
    question: How do I delete a folder that contains plans?
  - id: createProjectPlan
    intent: Create a project plan from a file
    question: How do I add a new plan to a project?
  - id: getProjectPlansList
    intent: List plans in a project
    question: Which plans are in a project?
  - id: getProjectPlan
    intent: Get one project plan
    question: What are the details of a single plan?
  - id: deletePlan
    intent: Delete a project plan
    question: How do I delete a plan from a project?
  phrasing_ops: 9
  slug: capmo-project-plans-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Room Listings API from Capmo — 1 operation(s) for project room listings.
  name: Capmo Project Room Listings API
  phrasing_intents:
  - id: getProjectRoomListings
    intent: List room listings in a project
    question: What room listings are in a project?
  phrasing_ops: 1
  slug: capmo-project-room-listings-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Site Journals API from Capmo — 2 operation(s) for project site journals.
  name: Capmo Project Site Journals API
  phrasing_intents:
  - id: getSiteJournalsPaginated
    intent: List site journals for a project
    question: How do I list site journals for a construction site project?
  - id: createSiteJournal
    intent: Record a site journal
    question: How do I record a site visit log for a project?
  - id: getSiteJournal
    intent: Get a site journal
    question: What did a specific site journal record?
  - id: updateSiteJournal
    intent: Update a site journal
    question: How do I correct the weather in a site journal?
  - id: deleteSiteJournal
    intent: Delete a site journal
    question: How do I delete a site journal and its entries?
  phrasing_ops: 5
  slug: capmo-project-site-journals-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Templates API from Capmo — 2 operation(s) for project templates.
  name: Capmo Project Templates API
  phrasing_intents:
  - id: getProjectTemplates
    intent: List project templates
    question: What project templates are available to start new projects?
  - id: getProjectTemplate
    intent: Get a project template
    question: How do I view the details of one project template?
  phrasing_ops: 2
  slug: capmo-project-templates-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Ticket Attachments API from Capmo — 2 operation(s) for project ticket attachments.
  name: Capmo Project Ticket Attachments API
  phrasing_intents:
  - id: getProjectTicketAttachments
    intent: List attachments on a project ticket
    question: Which files have been attached to a project ticket?
  - id: createProjectTicketAttachment
    intent: Attach a file to a project ticket
    question: How do I attach a file to a ticket in a project?
  - id: getProjectTicketAttachment
    intent: Get one project ticket attachment
    question: What are the details of a single file attached to a ticket?
  - id: deleteProjectTicketAttachment
    intent: Delete a project ticket attachment
    question: How do I remove a file from a project ticket?
  phrasing_ops: 4
  slug: capmo-project-ticket-attachments-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Ticket Categories API from Capmo — 1 operation(s) for project ticket categories.
  name: Capmo Project Ticket Categories API
  phrasing_intents:
  - id: getProjectTicketCategories
    intent: List a project's ticket categories
    question: What ticket categories exist for a project?
  phrasing_ops: 1
  slug: capmo-project-ticket-categories-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Ticket Comments API from Capmo — 1 operation(s) for project ticket comments.
  name: Capmo Project Ticket Comments API
  phrasing_intents:
  - id: getProjectTicketCommentsPaginated
    intent: List comments on a project ticket
    question: How do I read the comments on a ticket in a project?
  phrasing_ops: 1
  slug: capmo-project-ticket-comments-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Ticket Tags API from Capmo — 1 operation(s) for project ticket tags.
  name: Capmo Project Ticket Tags API
  phrasing_intents:
  - id: getProjectTicketTags
    intent: List a project's ticket tags
    question: What ticket tags are set on a project?
  phrasing_ops: 1
  slug: capmo-project-ticket-tags-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Ticket Types API from Capmo — 1 operation(s) for project ticket types.
  name: Capmo Project Ticket Types API
  phrasing_intents:
  - id: getProjectTicketTypes
    intent: List a project's ticket types
    question: What ticket types are available for a project?
  phrasing_ops: 1
  slug: capmo-project-ticket-types-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Project Tickets API from Capmo — 2 operation(s) for project tickets.
  name: Capmo Project Tickets API
  phrasing_intents:
  - id: getProjectTicketsPaginated
    intent: List tickets in a project
    question: How do I list all tickets in a project?
  - id: createProjectTicket
    intent: Create a project ticket
    question: How do I log a new ticket for a project?
  - id: getProjectTicket
    intent: Get one project ticket
    question: What status and responsible people does a specific ticket have?
  - id: updateProjectTicket
    intent: Update a project ticket
    question: How do I change the status or responsible people on a ticket?
  - id: deleteProjectTicket
    intent: Delete a project ticket
    question: How do I remove a ticket from a project?
  phrasing_ops: 5
  slug: capmo-project-tickets-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Projects API from Capmo — 3 operation(s) for projects.
  name: Capmo Projects API
  phrasing_intents:
  - id: getProjects
    intent: List construction projects
    question: Which construction projects do we have in Capmo?
  - id: createProject
    intent: Create a construction project
    question: How do I create a new construction project?
  - id: getProject
    intent: Get a construction project
    question: What are the details of one construction project?
  - id: updateProject
    intent: Update a construction project
    question: How do I change the status or volume of a project?
  - id: deleteProject
    intent: Delete a construction project
    question: How do I permanently delete a construction project?
  - id: archiveProject
    intent: Archive a construction project
    question: How do I archive a construction project?
  - id: unarchiveProject
    intent: Unarchive a project
    question: How do I bring a archived Capmo project back?
  phrasing_ops: 7
  slug: capmo-projects-api
- baseURL: https://api.capmo.de/api/v1
  baseurl_source: declared
  description: The Uploads API from Capmo — 3 operation(s) for uploads.
  name: Capmo Uploads API
  phrasing_intents:
  - id: getDocumentUploadUrl
    intent: Get an upload URL for a project document
    question: How do I upload a new document to a project?
  - id: getPlanUploadUrl
    intent: Get an upload URL for a plan file
    question: How do I upload a new plan file?
  - id: getTicketAttachmentUploadUrl
    intent: Get an upload URL for a ticket attachment
    question: How do I attach a file to a ticket?
  phrasing_ops: 3
  slug: capmo-uploads-api
artifact_total: 56
collections:
- collection_type: open
  name: Capmo REST Organisation Companies API
  slug: open-capmo-organisation-companies-api
- collection_type: open
  name: Capmo REST Organisation Companies Organisation Memberships API
  slug: open-capmo-organisation-memberships-api
- collection_type: open
  name: Capmo REST Organisation Companies Organisation People API
  slug: open-capmo-organisation-people-api
- collection_type: open
  name: Capmo REST Organisation Companies Organisation Projects API
  slug: open-capmo-organisation-projects-api
- collection_type: open
  name: Capmo REST Organisation Companies Other API
  slug: open-capmo-other-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Change Orders API
  slug: open-capmo-project-change-orders-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Companies API
  slug: open-capmo-project-companies-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Documents API
  slug: open-capmo-project-documents-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Memberships API
  slug: open-capmo-project-memberships-api
- collection_type: open
  name: Capmo REST Organisation Companies Project People API
  slug: open-capmo-project-people-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Permission Sets API
  slug: open-capmo-project-permission-sets-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Plans API
  slug: open-capmo-project-plans-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Room Listings API
  slug: open-capmo-project-room-listings-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Site Journals API
  slug: open-capmo-project-site-journals-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Templates API
  slug: open-capmo-project-templates-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Ticket Attachments API
  slug: open-capmo-project-ticket-attachments-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Ticket Categories API
  slug: open-capmo-project-ticket-categories-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Ticket Comments API
  slug: open-capmo-project-ticket-comments-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Ticket Tags API
  slug: open-capmo-project-ticket-tags-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Ticket Types API
  slug: open-capmo-project-ticket-types-api
- collection_type: open
  name: Capmo REST Organisation Companies Project Tickets API
  slug: open-capmo-project-tickets-api
- collection_type: open
  name: Capmo REST Organisation Companies Projects API
  slug: open-capmo-projects-api
- collection_type: open
  name: Capmo REST Organisation Companies Uploads API
  slug: open-capmo-uploads-api
- collection_type: open
  name: Capmo Webhook API
  slug: open-capmo-webhook-api-openapi-original
common:
- group: commercial
  href: https://artifacts.apis.io/capmo/plans/capmo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capmo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/capmo/capabilities/capmo-capability-edges.yml
  title: Capmo Business Capability Map
  type: CapabilityMap
  url: capabilities/capmo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.capmo.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://capmoapi.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://capmoapi.readme.io/reference/where-to-start
- group: docs
  title: ''
  type: APIReference
  url: https://capmoapi.readme.io/reference/where-to-start
- group: start
  title: ''
  type: GettingStarted
  url: https://capmoapi.readme.io/reference/where-to-start
- group: operate
  title: ''
  type: Support
  url: https://support.capmo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.capmo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capmo
- group: operate
  title: ''
  type: Roadmap
  url: https://portal.productboard.com/capmo/1-capmo-produktportal
- group: commercial
  title: ''
  type: Pricing
  url: https://www.capmo.com/en/preise
- group: start
  title: ''
  type: Login
  url: https://app.capmo.de/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.capmo.com/en/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.capmo.com/en/datenschutz
- group: operate
  title: ''
  type: StatusPage
  url: https://statuspage.capmo.de/
- group: design
  href: https://artifacts.apis.io/capmo/openapi/capmo-webhook-api-openapi-original.json
  title: ''
  type: Webhooks
  url: openapi/capmo-webhook-api-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/capmo/llms/capmo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capmo-llms.txt
- group: build
  href: https://artifacts.apis.io/capmo/packages/capmo-packages.yml
  title: ''
  type: Packages
  url: packages/capmo-packages.yml
- group: agent
  href: https://artifacts.apis.io/capmo/well-known/capmo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capmo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/capmo/mcp/capmo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/capmo-mcp.yml
- group: other
  href: https://artifacts.apis.io/capmo/overlays/capmo-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capmo-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/capmo/conformance/capmo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capmo-conformance.yml
- group: design
  href: https://artifacts.apis.io/capmo/errors/capmo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/capmo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/capmo/lifecycle/capmo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/capmo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/capmo/conventions/capmo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capmo-conventions.yml
- group: design
  href: https://artifacts.apis.io/capmo/data-model/capmo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/capmo-data-model.yml
- group: agent
  href: https://artifacts.apis.io/capmo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/capmo/security/capmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capmo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/capmo/agentic-access/capmo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/capmo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/capmo/authentication/capmo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capmo-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/capmo/terms/capmo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capmo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capmo/privacy/capmo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capmo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capmo/eligibility/capmo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capmo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/capmo/data-license/capmo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capmo-data-license.yml
created: '2026-07-17'
description: Capmo is a Munich-based construction project management platform ("Bauprojektmanagement-Software") for the DACH market, backed by Bessemer Venture Partners. Its web and mobile apps cover defect and task management (tickets), site journals (Bautagebuch), plans, documents, change orders, project and organisation contact books, and reporting for construction teams. Capmo exposes a public REST API (api.capmo.de, /api/v1) documented on ReadMe, with API-key authentication, cursor pagination, a 600 requests/minute rate limit, HMAC-signed webhooks for change-order events, and downloadable OpenAPI specifications for both the REST and Webhook surfaces.
finops:
- has_sources: true
  method: derived
  name: Capmo Finops
  primary_unit: ''
  service_category: ''
  slug: capmo-finops
  template: true
image: https://cdn.prod.website-files.com/620fb9c4a7a29bb3b2650350/652667d7d817b5862140ee97_Capmo_2310_Webclip.png
layout: provider
modified: '2026-07-18'
name: Capmo
nav: Providers
network: true
overview: 'Capmo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Organisation Companies API, Organisation Memberships API, Organisation People API, and 20 more. Tagged areas include Company, Vertical Software, Construction, Project Management, and Construction Technology.


  The Capmo catalog on APIs.io includes 1 Spectral governance ruleset.


  Capmo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 28 more developer resources.'
plans:
- name: Capmo Plans Pricing
  plan_count: 1
  slug: capmo-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Capmo API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 7
  slug: capmo-rules
score:
  band: developing
  composite: 51.7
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
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.68
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 53.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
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
screenshot: https://apis.io/screenshots/capmo/capmo-2026-07-25T204431.png
security:
- kind: authentication
  name: Capmo Authentication
  slug: capmo-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Capmo Domain Security
  slug: capmo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create a project and invite a member
  slug: capmo-create-project-and-invite
  url: https://artifacts.apis.io/capmo/skills/capmo-create-project-and-invite.md
- name: File a defect ticket with a photo attachment
  slug: capmo-file-ticket-with-attachment
  url: https://artifacts.apis.io/capmo/skills/capmo-file-ticket-with-attachment.md
- name: Record a daily site journal
  slug: capmo-record-site-journal
  url: https://artifacts.apis.io/capmo/skills/capmo-record-site-journal.md
slug: capmo
tags:
- Company
- Vertical Software
- Construction
- Project Management
- Construction Technology
- Field Management
- Buildings
- DACH
website: https://www.capmo.com/en/
---
