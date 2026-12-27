---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The IT Glue API is a JSON:API-conformant REST interface over the IT Glue IT-documentation platform — organizations, configurations, contacts, locations, passwords, documents, flexible assets and flexi
  name: IT Glue API
  slug: it-glue
- description: The Kaseya VSA 9 REST API lets third-party applications integrate with a VSA server and perform many of the tasks a VSA user performs in the product — agents, machine groups, organizations, assets, au
  name: Kaseya VSA 9 REST API
  slug: vsa9
- description: VSA 10 (formerly VSA X) exposes a REST API browsable from each tenant's own server at /api, with access controlled through VSA access tokens that carry explicit REST API (Read, Write) scopes, and thro
  name: Kaseya VSA 10 API
  slug: vsa10
- description: 'myITprocess is Kaseya''s strategic IT planning and QBR (quarterly business review) product for MSPs. It ships a REST API documented with Swagger UI at reporting.live.myitprocess.com, covering clients, '
  name: myITprocess API
  slug: myitprocess
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The AccountInvoiceSettings API from Kaseya — 5 operation(s) for accountinvoicesettings.
  name: Kaseya Account Invoice Settings API
  phrasing_intents:
  - id: AccountInvoiceSettings_Get
    intent: Get a company's invoice email settings
    question: Which email addresses receive invoices for a company?
  - id: AccountInvoiceSettings_Put
    intent: Update a company's invoice email settings
    question: How do I turn off invoice emailing for a company?
  - id: AccountInvoiceSettings_AddContactRecipients
    intent: Add contact email addresses to invoice recipients
    question: How do I add a customer contact's email to invoice recipients?
  - id: AccountInvoiceSettings_DeleteContactRecipient
    intent: Remove a contact from invoice recipients
    question: How do I stop emailing invoices to one customer contact?
  - id: AccountInvoiceSettings_AddResourceRecipients
    intent: Add resource email addresses to invoice recipients
    question: How do I add a technician's email to invoice recipients?
  - id: AccountInvoiceSettings_DeleteResourceRecipient
    intent: Remove a resource from invoice recipients
    question: How do I stop emailing invoices to one technician?
  phrasing_ops: 6
  slug: kaseya-accountinvoicesettings-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Accounts API from Kaseya — 10 operation(s) for accounts.
  name: Kaseya Accounts API
  phrasing_intents:
  - id: GetAccounts
    intent: Look up accounts by ID or name
    question: How do I find an account by its ID in BMS?
  - id: GetAccountsListSummary
    intent: Summarize accounts
    question: What's the total number of accounts in BMS?
  - id: GetAccountSummary
    intent: Get a summary of one account
    question: How do I see the summary of a single account?
  - id: GetAccountLocations
    intent: List locations of an account
    question: Which locations are attached to an account?
  - id: GetAccountLocation
    intent: Get one location of an account
    question: How do I view a single location on an account?
  - id: GetAccountContacts
    intent: List contacts on an account
    question: Who are the contacts on an account?
  - id: GetAccountContactSummaryInfo
    intent: Get summary info for an account contact
    question: How do I get summary info for a contact on an account?
  - id: GetAccountAlert
    intent: Get an alert on an account
    question: How do I read an alert on an account?
  phrasing_ops: 11
  slug: kaseya-accounts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ActionTypes API from Kaseya — 7 operation(s) for actiontypes.
  name: Kaseya Action Types API
  phrasing_intents:
  - id: ActionTypes_UrlParameterQuery
    intent: Search action types by name
    question: How do I find action types whose name matches a word?
  - id: ActionTypes_Query
    intent: Query action types with a filter
    question: Can I filter action types by a condition?
  - id: ActionTypes_QueryItem
    intent: Get an action type
    question: How do I look up one action type by ID?
  - id: ActionTypes_DeleteEntity
    intent: Delete an action type
    question: How do I delete an action type?
  - id: ActionTypes_UrlParameterQueryCount
    intent: Count action types by name
    question: How many action types match a name?
  - id: ActionTypes_QueryCount
    intent: Count action types matching a filter
    question: How many action types are defined in Datto|Autotask PSA?
  - id: ActionTypes_UpdateEntity
    intent: Update an action type
    question: How do I rename an action type?
  - id: ActionTypes_CreateEntity
    intent: Create an action type
    question: How do I add a new action type?
  phrasing_ops: 12
  slug: kaseya-actiontypes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The AdditionalInvoiceFieldValues API from Kaseya — 6 operation(s) for additionalinvoicefieldvalues.
  name: Kaseya Additional Invoice Field Values API
  phrasing_intents:
  - id: AdditionalInvoiceFieldValues_UrlParameterQuery
    intent: Search additional invoice field values by name
    question: How do I find an additional invoice field value by its name?
  - id: AdditionalInvoiceFieldValues_Query
    intent: Search additional invoice field values with a POST body
    question: Can I filter extra invoice field values with a POST body filter?
  - id: AdditionalInvoiceFieldValues_QueryItem
    intent: Get one additional invoice field value
    question: How do I look up a single extra invoice field value by ID?
  - id: AdditionalInvoiceFieldValues_UrlParameterQueryCount
    intent: Count additional invoice field values by name
    question: How many extra invoice field values match a name?
  - id: AdditionalInvoiceFieldValues_QueryCount
    intent: Count invoice field values with a body filter
    question: How many additional invoice field values does a filtered count return?
  - id: AdditionalInvoiceFieldValues_QueryEntityInformation
    intent: Get entity information for invoice field values
    question: What does the entity information for additional invoice field values describe?
  - id: AdditionalInvoiceFieldValues_QueryFieldDefinitions
    intent: List standard field definitions for invoice field values
    question: What fields does the additional invoice field value entity define?
  - id: AdditionalInvoiceFieldValues_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions for invoice field values
    question: Which custom user-defined fields exist for additional invoice field values?
  phrasing_ops: 8
  slug: kaseya-additionalinvoicefieldvalues-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Admin API from Kaseya — 1 operation(s) for admin.
  name: Kaseya Admin API
  phrasing_intents:
  - id: putV2AdminCompanysettings
    intent: Replace company admin settings
    question: How do I reset the admin settings for a company module?
  phrasing_ops: 1
  slug: kaseya-admin-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The AgentProcedure API from Kaseya — 1 operation(s) for agentprocedure.
  name: Kaseya Agent Procedure API
  phrasing_intents:
  - id: GetAgentProcedures
    intent: List agent procedures
    question: What agent procedures are available for an integration type?
  phrasing_ops: 1
  slug: kaseya-agentprocedure-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Appointments API from Kaseya — 7 operation(s) for appointments.
  name: Kaseya Appointments API
  phrasing_intents:
  - id: Appointments_UrlParameterQuery
    intent: Search appointments with a GET query
    question: How do I find appointments matching a search term with a simple GET query?
  - id: Appointments_Query
    intent: Search appointments with a POST body
    question: Can I send a complex appointment search filter in a POST body?
  - id: Appointments_QueryItem
    intent: Get one appointment
    question: How do I look up a single appointment by its ID?
  - id: Appointments_DeleteEntity
    intent: Delete an appointment
    question: How do I cancel an appointment?
  - id: Appointments_UrlParameterQueryCount
    intent: Count appointments with a GET query
    question: How many appointments match a search term?
  - id: Appointments_QueryCount
    intent: Count appointments with a POST body
    question: Can I count appointments using a POST body filter?
  - id: Appointments_UpdateEntity
    intent: Replace an appointment
    question: How do I reschedule an existing appointment by replacing it?
  - id: Appointments_CreateEntity
    intent: Create an appointment
    question: How do I schedule a new appointment?
  phrasing_ops: 12
  slug: kaseya-appointments-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The ApprovalRoutes API from Kaseya — 1 operation(s) for approvalroutes.
  name: Kaseya Approval Routes API
  phrasing_intents:
  - id: GetApprovalRoutesLookup
    intent: Look up approval routes
    question: What approval routes are configured for my system?
  phrasing_ops: 1
  slug: kaseya-approvalroutes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleAttachments API from Kaseya — 5 operation(s) for articleattachments.
  name: Kaseya Article Attachments API
  phrasing_intents:
  - id: ArticleAttachments_QueryEntityInformation
    intent: Get article attachment metadata
    question: What fields are available on article attachments?
  - id: ArticleAttachments_QueryFieldDefinitions
    intent: List article attachment field definitions
    question: Which fields can I attach articles to?
  - id: ArticleAttachments_UrlParameterQuery
    intent: Search article attachments by keyword
    question: How do I find article attachments that mention a keyword?
  - id: ArticleAttachments_Query
    intent: Query article attachments with a body filter
    question: Can I filter article attachments with a request body?
  - id: ArticleAttachments_QueryItem
    intent: Get an article attachment
    question: How do I fetch one article attachment by ID?
  - id: ArticleAttachments_UrlParameterQueryCount
    intent: Count article attachments by keyword
    question: How many article attachments mention a keyword?
  - id: ArticleAttachments_QueryCount
    intent: Count article attachments with a JSON query
    question: How many article attachments match a JSON query body with a filter?
  phrasing_ops: 7
  slug: kaseya-articleattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleAttachmentsChild API from Kaseya — 2 operation(s) for articleattachmentschild.
  name: Kaseya Article Attachments Child API
  phrasing_intents:
  - id: ArticleAttachmentsChild_Query
    intent: List attachments on a knowledge base article
    question: What files are attached to a knowledge base article?
  - id: ArticleAttachmentsChild_CreateEntity
    intent: Attach a file to a knowledge base article
    question: How do I attach a file to a knowledge base article?
  - id: ArticleAttachmentsChild_QueryItem
    intent: Get one attachment on a knowledge base article
    question: What are the details of a specific attachment on a knowledge base article?
  - id: ArticleAttachmentsChild_DeleteEntity
    intent: Delete an attachment from a knowledge base article
    question: How do I remove an attachment from a knowledge base article?
  phrasing_ops: 4
  slug: kaseya-articleattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleConfigurationItemCategoryAssociations API from Kaseya — 6 operation(s) for articleconfigurationitemcategoryassociations.
  name: Kaseya Article Configuration Item Category Associations API
  phrasing_intents:
  - id: ArticleConfigurationItemCategoryAssociations_UrlParameterQuery
    intent: Search article item category associations
    question: How do I find article configuration item category associations by a search term?
  - id: ArticleConfigurationItemCategoryAssociations_Query
    intent: Search article item category associations with a POST body
    question: Can I filter article item category associations with a POST body?
  - id: ArticleConfigurationItemCategoryAssociations_QueryItem
    intent: Get an article item category association
    question: How do I look up one article item category association by ID?
  - id: ArticleConfigurationItemCategoryAssociations_UrlParameterQueryCount
    intent: Count article item category associations
    question: How many article item category associations match a search?
  - id: ArticleConfigurationItemCategoryAssociations_QueryCount
    intent: Count article category associations
    question: How many article configuration item category associations are there?
  - id: ArticleConfigurationItemCategoryAssociations_QueryEntityInformation
    intent: Get article category association entity info
    question: What is the entity information for article configuration item category associations?
  - id: ArticleConfigurationItemCategoryAssociations_QueryFieldDefinitions
    intent: List article category association fields
    question: Which fields exist on article configuration item category associations?
  - id: ArticleConfigurationItemCategoryAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined article fields
    question: What user-defined fields does the article category association entity have?
  phrasing_ops: 8
  slug: kaseya-articleconfigurationitemcategoryassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleConfigurationItemCategoryAssociationsChild API from Kaseya — 5 operation(s) for articleconfigurationitemcategoryassociationschild.
  name: Kaseya Article Configuration Item Category Associations Child API
  phrasing_intents:
  - id: ArticleConfigurationItemCategoryAssociationsChild_Query
    intent: List categories linked to a knowledge base article
    question: Which configuration item categories are linked to a knowledge base article?
  - id: ArticleConfigurationItemCategoryAssociationsChild_CreateEntity
    intent: Link a category to a knowledge base article
    question: How do I attach an installed product category to a knowledge base article?
  - id: ArticleConfigurationItemCategoryAssociationsChild_QueryItem
    intent: Get one configuration item category link on an article
    question: What installed product category is one link on a knowledge base article pointing to?
  - id: ArticleConfigurationItemCategoryAssociationsChild_DeleteEntity
    intent: Unlink a category from a knowledge base article
    question: How do I detach a category from a knowledge base article?
  - id: ArticleConfigurationItemCategoryAssociationsChild_QueryEntityInformation
    intent: Get category association metadata for an article
    question: What does the configuration item category association entity look like on a knowledge base article?
  - id: ArticleConfigurationItemCategoryAssociationsChild_QueryFieldDefinitions
    intent: List field definitions for article category links
    question: Which fields make up a knowledge base article's category association?
  - id: ArticleConfigurationItemCategoryAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields in article category associations
    question: Which user-defined fields apply to the category associations on a knowledge base article?
  phrasing_ops: 7
  slug: kaseya-articleconfigurationitemcategoryassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleNotes API from Kaseya — 6 operation(s) for articlenotes.
  name: Kaseya Article Notes API
  slug: kaseya-articlenotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleNotesChild API from Kaseya — 5 operation(s) for articlenoteschild.
  name: Kaseya Article Notes Child API
  phrasing_intents:
  - id: ArticleNotesChild_Query
    intent: List notes on a knowledge base article
    question: What notes are attached to a knowledge base article?
  - id: ArticleNotesChild_UpdateEntity
    intent: Replace a note on a knowledge base article
    question: How do I overwrite an existing note on a knowledge base article?
  - id: ArticleNotesChild_CreateEntity
    intent: Add a note to a knowledge base article
    question: How do I add a new note to a knowledge base article?
  - id: ArticleNotesChild_PatchEntity
    intent: Change a note on a knowledge base article
    question: How do I change just the description of a note on a knowledge base article?
  - id: ArticleNotesChild_QueryItem
    intent: Get one note on a knowledge base article
    question: What title and description does a specific note on a knowledge base article have?
  - id: ArticleNotesChild_DeleteEntity
    intent: Delete a note from a knowledge base article
    question: How do I delete a note from a knowledge base article?
  - id: ArticleNotesChild_QueryEntityInformation
    intent: Get metadata about the note entity
    question: What fields does the note entity on a knowledge base article have?
  - id: ArticleNotesChild_QueryFieldDefinitions
    intent: List the fields of the note entity
    question: Which fields make up a note on a knowledge base article?
  phrasing_ops: 9
  slug: kaseya-articlenoteschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticlePlainTextContent API from Kaseya — 6 operation(s) for articleplaintextcontent.
  name: Kaseya Article Plain Text Content API
  phrasing_intents:
  - id: ArticlePlainTextContent_UrlParameterQuery
    intent: Search plain text content articles by keyword
    question: How do I find articles whose plain text contains a keyword?
  - id: ArticlePlainTextContent_Query
    intent: Search plain text content articles with a POST body
    question: Can I search articles by text content with a POST body filter?
  - id: ArticlePlainTextContent_QueryItem
    intent: Get one plain text content article
    question: How do I read the plain text of a single article?
  - id: ArticlePlainTextContent_UrlParameterQueryCount
    intent: Count plain text content articles by keyword
    question: How many articles contain a given keyword?
  - id: ArticlePlainTextContent_QueryCount
    intent: Count plain text content articles with a POST body
    question: Can I count articles matching a text filter in a POST body?
  - id: ArticlePlainTextContent_QueryEntityInformation
    intent: Get article plain text content entity info
    question: What entity information does Autotask expose for article plain text content?
  - id: ArticlePlainTextContent_QueryFieldDefinitions
    intent: List article plain text content field definitions
    question: What are the standard field definitions for article plain text content?
  - id: ArticlePlainTextContent_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for article plain text content
    question: What custom user-defined fields exist for article plain text content?
  phrasing_ops: 8
  slug: kaseya-articleplaintextcontent-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticlePlainTextContentChild API from Kaseya — 5 operation(s) for articleplaintextcontentchild.
  name: Kaseya Article Plain Text Content Child API
  phrasing_intents:
  - id: ArticlePlainTextContentChild_Query
    intent: Get the plain text of a knowledge base article
    question: How do I read the plain text content of a knowledge base article?
  - id: ArticlePlainTextContentChild_UpdateEntity
    intent: Replace a knowledge base article's plain text
    question: How do I overwrite the plain text of a knowledge base article?
  - id: ArticlePlainTextContentChild_PatchEntity
    intent: Partially update a knowledge base article's plain text
    question: How do I change just the plain text of a knowledge base article?
  - id: ArticlePlainTextContentChild_QueryItem
    intent: Get one plain text content item of an article
    question: How do I read a single plain text content item inside a knowledge base article?
  - id: ArticlePlainTextContentChild_QueryEntityInformation
    intent: Get metadata about the article plain text entity
    question: What metadata is available for the plain text content of a knowledge base article?
  - id: ArticlePlainTextContentChild_QueryFieldDefinitions
    intent: List fields of the article plain text entity
    question: Which fields make up the plain text content of a knowledge base article?
  - id: ArticlePlainTextContentChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of the article plain text entity
    question: Which user-defined fields exist on the plain text content of a knowledge base article?
  phrasing_ops: 7
  slug: kaseya-articleplaintextcontentchild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleTagAssociations API from Kaseya — 6 operation(s) for articletagassociations.
  name: Kaseya Article Tag Associations API
  phrasing_intents:
  - id: ArticleTagAssociations_UrlParameterQuery
    intent: Search article tag associations by keyword
    question: How do I find article tag associations that match a keyword?
  - id: ArticleTagAssociations_Query
    intent: Search article tag associations with a POST body
    question: Can I search article tag associations with a filter in a POST body?
  - id: ArticleTagAssociations_QueryItem
    intent: Get one article tag association
    question: How do I look up a single article tag association by ID?
  - id: ArticleTagAssociations_UrlParameterQueryCount
    intent: Count article tag associations by keyword
    question: How many article tag associations match a keyword?
  - id: ArticleTagAssociations_QueryCount
    intent: Count article tag associations by JSON filter
    question: How many article tag associations match a filter I send in a POST body?
  - id: ArticleTagAssociations_QueryEntityInformation
    intent: Get article tag associations entity info
    question: What fields can I query on article tag associations?
  - id: ArticleTagAssociations_QueryFieldDefinitions
    intent: List the fields on article tag associations
    question: Which fields are available on the article tag associations entity?
  - id: ArticleTagAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on article tag associations
    question: What user-defined fields exist on article tag associations?
  phrasing_ops: 8
  slug: kaseya-articletagassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleTagAssociationsChild API from Kaseya — 5 operation(s) for articletagassociationschild.
  name: Kaseya Article Tag Associations Child API
  phrasing_intents:
  - id: ArticleTagAssociationsChild_Query
    intent: List tags assigned to a knowledge base article
    question: Which tags are attached to a particular knowledge base article?
  - id: ArticleTagAssociationsChild_CreateEntity
    intent: Tag a knowledge base article with a tag
    question: How do I tag a knowledge base article with a specific tag?
  - id: ArticleTagAssociationsChild_QueryItem
    intent: Get one tag association on a knowledge base article
    question: What tag and article does a specific tag association record link?
  - id: ArticleTagAssociationsChild_DeleteEntity
    intent: Untag a knowledge base article
    question: How do I remove a tag from a knowledge base article?
  - id: ArticleTagAssociationsChild_QueryEntityInformation
    intent: Get metadata about the tag association entity
    question: What entity type is the tag association on knowledge base articles?
  - id: ArticleTagAssociationsChild_QueryFieldDefinitions
    intent: List fields of the tag association entity
    question: Which fields make up a knowledge base article tag association?
  - id: ArticleTagAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of the tag association entity
    question: What user-defined fields exist on knowledge base article tag associations?
  phrasing_ops: 7
  slug: kaseya-articletagassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleTicketAssociations API from Kaseya — 6 operation(s) for articleticketassociations.
  name: Kaseya Article Ticket Associations API
  phrasing_intents:
  - id: ArticleTicketAssociations_UrlParameterQuery
    intent: Search article-ticket associations by keyword
    question: How do I find the knowledge base articles linked to a ticket?
  - id: ArticleTicketAssociations_Query
    intent: Query article-ticket associations with a body filter
    question: Can I filter article-ticket associations with a POST body?
  - id: ArticleTicketAssociations_QueryItem
    intent: Get one article-ticket association
    question: How do I look up a single article-ticket association?
  - id: ArticleTicketAssociations_UrlParameterQueryCount
    intent: Count article-ticket associations by keyword
    question: How many article-ticket associations match a keyword?
  - id: ArticleTicketAssociations_QueryCount
    intent: Count article-ticket associations with a body filter
    question: Can I count article-ticket associations with a POST body?
  - id: ArticleTicketAssociations_QueryEntityInformation
    intent: Get article-ticket association entity info
    question: What fields does the article-ticket association entity have?
  - id: ArticleTicketAssociations_QueryFieldDefinitions
    intent: List article-ticket association fields
    question: Which fields can I read on article-ticket associations?
  - id: ArticleTicketAssociations_QueryUserDefinedFieldDefinitions
    intent: Get article-ticket association UDFs
    question: What user-defined fields exist on article-ticket associations?
  phrasing_ops: 8
  slug: kaseya-articleticketassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleTicketAssociationsChild API from Kaseya — 5 operation(s) for articleticketassociationschild.
  name: Kaseya Article Ticket Associations Child API
  phrasing_intents:
  - id: ArticleTicketAssociationsChild_Query
    intent: List ticket associations for a knowledge base article
    question: Which tickets are linked to a particular knowledge base article?
  - id: ArticleTicketAssociationsChild_CreateEntity
    intent: Link a ticket to a knowledge base article
    question: How do I associate a ticket with a knowledge base article?
  - id: ArticleTicketAssociationsChild_QueryItem
    intent: Get one ticket association for an article
    question: What ticket is linked to a specific article association?
  - id: ArticleTicketAssociationsChild_DeleteEntity
    intent: Unlink a ticket from a knowledge base article
    question: How do I remove a ticket link from a knowledge base article?
  - id: ArticleTicketAssociationsChild_QueryEntityInformation
    intent: Get metadata about the article-ticket association entity
    question: What entity type do article-ticket associations use?
  - id: ArticleTicketAssociationsChild_QueryFieldDefinitions
    intent: List fields on article-ticket associations
    question: Which fields make up an article-ticket association?
  - id: ArticleTicketAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on article-ticket associations
    question: Which user-defined fields are on article-ticket associations?
  phrasing_ops: 7
  slug: kaseya-articleticketassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleToArticleAssociations API from Kaseya — 6 operation(s) for articletoarticleassociations.
  name: Kaseya Article To Article Associations API
  slug: kaseya-articletoarticleassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleToArticleAssociationsChild API from Kaseya — 5 operation(s) for articletoarticleassociationschild.
  name: Kaseya Article To Article Associations Child API
  phrasing_intents:
  - id: ArticleToArticleAssociationsChild_Query
    intent: List knowledge base article associations
    question: Which knowledge base articles are linked to a given parent article?
  - id: ArticleToArticleAssociationsChild_CreateEntity
    intent: Link a knowledge base article to another
    question: How do I link one knowledge base article to another?
  - id: ArticleToArticleAssociationsChild_QueryItem
    intent: Get one knowledge base article association
    question: What does a single article association record contain?
  - id: ArticleToArticleAssociationsChild_DeleteEntity
    intent: Remove a knowledge base article association
    question: How do I unlink two knowledge base articles?
  - id: ArticleToArticleAssociationsChild_QueryEntityInformation
    intent: Get the article association entity definition
    question: What fields does a knowledge base article association record have?
  - id: ArticleToArticleAssociationsChild_QueryFieldDefinitions
    intent: List fields of article association records
    question: Which fields make up a knowledge base article association record?
  - id: ArticleToArticleAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of article associations
    question: What user-defined fields exist on knowledge base article associations?
  phrasing_ops: 7
  slug: kaseya-articletoarticleassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleToDocumentAssociations API from Kaseya — 6 operation(s) for articletodocumentassociations.
  name: Kaseya Article To Document Associations API
  phrasing_intents:
  - id: ArticleToDocumentAssociations_UrlParameterQuery
    intent: Search article to document associations by keyword
    question: How do I find the knowledge base articles linked to a given document?
  - id: ArticleToDocumentAssociations_Query
    intent: Search article to document associations with a body
    question: Can I filter article-document associations with a JSON body instead of URL parameters?
  - id: ArticleToDocumentAssociations_QueryItem
    intent: Get one article to document association
    question: How do I look up a single article-document association by ID?
  - id: ArticleToDocumentAssociations_UrlParameterQueryCount
    intent: Count article to document associations by keyword
    question: How many article-document associations match a keyword?
  - id: ArticleToDocumentAssociations_QueryCount
    intent: Count article to document associations with a body
    question: Can I count article-document associations with a JSON body?
  - id: ArticleToDocumentAssociations_QueryEntityInformation
    intent: Get Article to Document Association entity info
    question: What record type and fields does Article to Document Association have?
  - id: ArticleToDocumentAssociations_QueryFieldDefinitions
    intent: List Article to Document Association fields
    question: Which fields can I read and write on article-document associations?
  - id: ArticleToDocumentAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on Article to Document Association
    question: What user-defined fields are set up for article-document associations?
  phrasing_ops: 8
  slug: kaseya-articletodocumentassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ArticleToDocumentAssociationsChild API from Kaseya — 5 operation(s) for articletodocumentassociationschild.
  name: Kaseya Article To Document Associations Child API
  phrasing_intents:
  - id: ArticleToDocumentAssociationsChild_Query
    intent: List documents linked to a knowledge base article
    question: Which documents are attached to a knowledge base article?
  - id: ArticleToDocumentAssociationsChild_CreateEntity
    intent: Link a document to a knowledge base article
    question: How do I attach a document to a knowledge base article?
  - id: ArticleToDocumentAssociationsChild_QueryItem
    intent: Get one document association for an article
    question: What document and article does a specific association record link?
  - id: ArticleToDocumentAssociationsChild_DeleteEntity
    intent: Remove a document from a knowledge base article
    question: How do I unlink a document from a knowledge base article?
  - id: ArticleToDocumentAssociationsChild_QueryEntityInformation
    intent: Get the document association entity definition
    question: What fields does a document association record have?
  - id: ArticleToDocumentAssociationsChild_QueryFieldDefinitions
    intent: List fields of document associations
    question: Which fields make up a document association record?
  - id: ArticleToDocumentAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of document associations
    question: Which user-defined fields exist on document associations?
  phrasing_ops: 7
  slug: kaseya-articletodocumentassociationschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Assignees API from Kaseya — 4 operation(s) for assignees.
  name: Kaseya Assignees API
  phrasing_intents:
  - id: GetAssignees
    intent: List HR assignees
    question: Who are the HR assignees in my account?
  - id: GetAssigneeLookups
    intent: Look up assignees by ID
    question: Can I get assignee IDs and names for a list of IDs?
  - id: GetAssigneesCount
    intent: Count HR assignees
    question: How many HR assignees are there?
  - id: GetEmployeeRoleLookups
    intent: List roles for an assignee
    question: Which roles does a particular assignee hold?
  phrasing_ops: 4
  slug: kaseya-assignees-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The AttachmentInfo API from Kaseya — 6 operation(s) for attachmentinfo.
  name: Kaseya Attachment Info API
  phrasing_intents:
  - id: AttachmentInfo_UrlParameterQuery
    intent: Search attachment info by keyword
    question: How do I find attachments by a keyword?
  - id: AttachmentInfo_Query
    intent: Search attachment info with a POST body
    question: Can I filter attachment info with a POST body?
  - id: AttachmentInfo_QueryItem
    intent: Get one attachment info record
    question: How do I look up a single attachment?
  - id: AttachmentInfo_UrlParameterQueryCount
    intent: Count attachments matching a keyword
    question: How many attachments match a keyword?
  - id: AttachmentInfo_QueryCount
    intent: Count attachment info records by filter body
    question: How many attachment info records match a filter I send in a POST body?
  - id: AttachmentInfo_QueryEntityInformation
    intent: Get attachment entity information
    question: What does the attachment info entity look like overall in Autotask PSA?
  - id: AttachmentInfo_QueryFieldDefinitions
    intent: List attachment info field definitions
    question: Which standard fields are defined on attachment info records?
  - id: AttachmentInfo_QueryUserDefinedFieldDefinitions
    intent: List attachment info user-defined fields
    question: What user-defined fields exist on attachment info records?
  phrasing_ops: 8
  slug: kaseya-attachmentinfo-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Attachments API from Kaseya — 6 operation(s) for attachments.
  name: Kaseya Attachments API
  phrasing_intents:
  - id: GetAttachments
    intent: List attachments on an object
    question: What attachments are attached to a ticket or contact?
  - id: Post
    intent: Attach a file to an object
    question: How do I attach a file to a ticket or contact?
  - id: GetAttachment
    intent: Get one attachment on an object
    question: How do I fetch a single attachment on a ticket?
  - id: DeleteAttachment
    intent: Delete an attachment from an object
    question: How do I remove an attachment from a ticket?
  - id: PutAttachment
    intent: Rename an attachment on an object
    question: How do I rename an attachment already on a ticket?
  - id: DownloadAttachment
    intent: Download an attachment
    question: How do I download an attachment from a ticket?
  - id: PostTempAttachment
    intent: Upload a temporary attachment
    question: How do I upload a file that is not yet attached to anything?
  - id: DeleteAttachments
    intent: Delete several attachments
    question: How do I delete multiple attachments at once?
  phrasing_ops: 9
  slug: kaseya-attachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The AuthenticateApiIntegration API from Kaseya — 1 operation(s) for authenticateapiintegration.
  name: Kaseya Authenticate API Integration API
  phrasing_intents:
  - id: AuthenticateApiIntegration_QueryAuthenticate
    intent: Authenticate an API integration
    question: How do I authenticate an API integration with my user name and secret?
  phrasing_ops: 1
  slug: kaseya-authenticateapiintegration-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The AutotaskVersionApiIntegration API from Kaseya — 1 operation(s) for autotaskversionapiintegration.
  name: Kaseya Autotask Version API Integration API
  phrasing_intents:
  - id: AutotaskVersionApiIntegration_QueryVersionInformation
    intent: Check the Autotask version API integration
    question: Is the Autotask version API integration working?
  phrasing_ops: 1
  slug: kaseya-autotaskversionapiintegration-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The BatchActionLog API from Kaseya — 1 operation(s) for batchactionlog.
  name: Kaseya Batch Action Log API
  phrasing_intents:
  - id: GetAllBatchActionLogs
    intent: Get the logs of a batch action job
    question: What did each step of a batch action job report?
  phrasing_ops: 1
  slug: kaseya-batchactionlog-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The BillingItemApprovalLevels API from Kaseya — 7 operation(s) for billingitemapprovallevels.
  name: Kaseya Billing Item Approval Levels API
  phrasing_intents:
  - id: BillingItemApprovalLevels_UrlParameterQuery
    intent: Search billing item approval levels by keyword
    question: Which billing item approval levels exist for a given keyword?
  - id: BillingItemApprovalLevels_Query
    intent: Query billing item approval levels with a filter
    question: How do I filter billing item approval levels with a query?
  - id: BillingItemApprovalLevels_QueryItem
    intent: Get one billing item approval level
    question: What approval level and resource does a specific billing item approval level have?
  - id: BillingItemApprovalLevels_UrlParameterQueryCount
    intent: Count billing item approval levels matching a keyword
    question: How many billing item approval levels match a keyword?
  - id: BillingItemApprovalLevels_QueryCount
    intent: Count billing item approval levels matching a filter
    question: How many billing item approval levels match a filter?
  - id: BillingItemApprovalLevels_CreateEntity
    intent: Create a billing item approval level
    question: How do I set up a new approval level for billing items?
  - id: BillingItemApprovalLevels_QueryEntityInformation
    intent: Get information about billing item approval levels
    question: What is the billing item approval levels entity in the billing API?
  - id: BillingItemApprovalLevels_QueryFieldDefinitions
    intent: List fields of billing item approval levels
    question: Which fields make up a billing item approval level record?
  phrasing_ops: 9
  slug: kaseya-billingitemapprovallevels-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The BillingItems API from Kaseya — 7 operation(s) for billingitems.
  name: Kaseya Billing Items API
  phrasing_intents:
  - id: BillingItems_UrlParameterQuery
    intent: Search billing items with a URL query
    question: Can I search billing items by a text query passed in the URL?
  - id: BillingItems_Query
    intent: Search billing items with a POST body
    question: Can I send a billing items search filter in a JSON body instead of the URL?
  - id: BillingItems_QueryItem
    intent: Get a billing item
    question: How do I look up one billing item by its ID?
  - id: BillingItems_UrlParameterQueryCount
    intent: Count billing items with a URL query
    question: How many billing items match a search string in the URL?
  - id: BillingItems_QueryCount
    intent: Count billing items with a JSON filter
    question: How many billing items match a filter I send in a POST body?
  - id: BillingItems_UpdateEntity
    intent: Replace a billing item
    question: How do I overwrite a billing item's fields completely?
  - id: BillingItems_PatchEntity
    intent: Change selected fields of a billing item
    question: Can I change just the quantity or rate of a billing item without resending everything?
  - id: BillingItems_QueryEntityInformation
    intent: Get billing items entity information
    question: What does the billing items entity look like in Autotask?
  phrasing_ops: 10
  slug: kaseya-billingitems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ChangeOrderCharges API from Kaseya — 7 operation(s) for changeordercharges.
  name: Kaseya Change Order Charges API
  phrasing_intents:
  - id: ChangeOrderCharges_UrlParameterQuery
    intent: Search change order charges by query string
    question: How do I find change order charges using a search string in the URL?
  - id: ChangeOrderCharges_Query
    intent: Search change order charges with a POST body
    question: Can I filter change order charges with a POST body search?
  - id: ChangeOrderCharges_QueryItem
    intent: Get one change order charge
    question: How do I look up a single change order charge by ID?
  - id: ChangeOrderCharges_DeleteEntity
    intent: Delete a change order charge
    question: How do I delete a change order charge?
  - id: ChangeOrderCharges_UrlParameterQueryCount
    intent: Count change order charges by query string
    question: How many change order charges match a search string in the URL?
  - id: ChangeOrderCharges_QueryCount
    intent: Count change order charges with a POST body
    question: Can I count change order charges using a POST body filter?
  - id: ChangeOrderCharges_UpdateEntity
    intent: Replace a change order charge
    question: How do I overwrite a change order charge's fields?
  - id: ChangeOrderCharges_CreateEntity
    intent: Create a change order charge
    question: How do I add a new charge to a change order?
  phrasing_ops: 12
  slug: kaseya-changeordercharges-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ChangeRequestLinks API from Kaseya — 7 operation(s) for changerequestlinks.
  name: Kaseya Change Request Links API
  phrasing_intents:
  - id: ChangeRequestLinks_UrlParameterQuery
    intent: Search change request links by text
    question: How do I find change request links that mention a keyword?
  - id: ChangeRequestLinks_Query
    intent: Query change request links with a POST body
    question: Can I filter change request links with a POST body query?
  - id: ChangeRequestLinks_QueryItem
    intent: Get one change request link
    question: How do I look up a single change request link by ID?
  - id: ChangeRequestLinks_DeleteEntity
    intent: Delete a change request link
    question: How do I delete a change request link?
  - id: ChangeRequestLinks_UrlParameterQueryCount
    intent: Count change request links by text
    question: How many change request links match a keyword?
  - id: ChangeRequestLinks_QueryCount
    intent: Count change request links by filter
    question: How many change request links match a filter I send in a request body?
  - id: ChangeRequestLinks_CreateEntity
    intent: Link a change request to a problem or incident
    question: How do I link a change request to an incident ticket?
  - id: ChangeRequestLinks_QueryEntityInformation
    intent: Get change request links entity info
    question: What metadata is available about the change request links entity?
  phrasing_ops: 10
  slug: kaseya-changerequestlinks-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The ChartOfAccount API from Kaseya — 4 operation(s) for chartofaccount.
  name: Kaseya Chart Of Account API
  phrasing_intents:
  - id: GetChartOfAccounts
    intent: List the chart of accounts
    question: What accounts are in my chart of accounts?
  - id: GetChartOfAccountsLookup
    intent: Look up child accounts under a parent
    question: Which child accounts sit under a given parent account code?
  - id: GetChartOfAccountTypes
    intent: List account types
    question: What account types are available, like income or expense?
  - id: GetChartOfAccountTypesLookUp
    intent: Look up account types by code
    question: Can I get an account type by its code?
  phrasing_ops: 4
  slug: kaseya-chartofaccount-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ChecklistLibraries API from Kaseya — 7 operation(s) for checklistlibraries.
  name: Kaseya Checklist Libraries API
  phrasing_intents:
  - id: ChecklistLibraries_UrlParameterQuery
    intent: Search checklist libraries by name
    question: How do I find checklist libraries whose name matches a keyword?
  - id: ChecklistLibraries_Query
    intent: Query checklist libraries with a filter
    question: Can I filter checklist libraries and page through the results?
  - id: ChecklistLibraries_QueryItem
    intent: Get one checklist library
    question: How do I look up a single checklist library by ID?
  - id: ChecklistLibraries_DeleteEntity
    intent: Delete a checklist library
    question: How do I delete a checklist library?
  - id: ChecklistLibraries_UrlParameterQueryCount
    intent: Count checklist libraries by name
    question: How many checklist libraries match a keyword?
  - id: ChecklistLibraries_QueryCount
    intent: Count checklist libraries by filter
    question: How many checklist libraries meet a structured filter condition?
  - id: ChecklistLibraries_UpdateEntity
    intent: Replace a checklist library
    question: How do I fully replace a checklist library's name and description?
  - id: ChecklistLibraries_CreateEntity
    intent: Create a checklist library
    question: How do I create a new checklist library?
  phrasing_ops: 12
  slug: kaseya-checklistlibraries-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ChecklistLibraryChecklistItems API from Kaseya — 6 operation(s) for checklistlibrarychecklistitems.
  name: Kaseya Checklist Library Checklist Items API
  phrasing_intents:
  - id: ChecklistLibraryChecklistItems_UrlParameterQuery
    intent: Search checklist library items by text
    question: How do I find checklist items that mention a word in their name?
  - id: ChecklistLibraryChecklistItems_Query
    intent: Query checklist library items with a body filter
    question: Can I filter checklist library items with a JSON body filter?
  - id: ChecklistLibraryChecklistItems_QueryItem
    intent: Get one checklist library item
    question: How do I look up a single checklist item by ID?
  - id: ChecklistLibraryChecklistItems_UrlParameterQueryCount
    intent: Count checklist library items by text
    question: How many checklist library items match a search term?
  - id: ChecklistLibraryChecklistItems_QueryCount
    intent: Count checklist library items by filter
    question: How many checklist items are in the checklist library?
  - id: ChecklistLibraryChecklistItems_QueryEntityInformation
    intent: Get checklist library items entity information
    question: What does the entity information for checklist library items tell me?
  - id: ChecklistLibraryChecklistItems_QueryFieldDefinitions
    intent: List checklist library item fields
    question: Which fields can I query on checklist library items?
  - id: ChecklistLibraryChecklistItems_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on checklist items
    question: What user-defined fields are on checklist library items?
  phrasing_ops: 8
  slug: kaseya-checklistlibrarychecklistitems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ChecklistLibraryChecklistItemsChild API from Kaseya — 5 operation(s) for checklistlibrarychecklistitemschild.
  name: Kaseya Checklist Library Checklist Items Child API
  phrasing_intents:
  - id: ChecklistLibraryChecklistItemsChild_Query
    intent: List checklist items in a checklist library
    question: What tasks are in a particular checklist library?
  - id: ChecklistLibraryChecklistItemsChild_UpdateEntity
    intent: Replace a checklist item
    question: How do I overwrite a checklist item's name or position?
  - id: ChecklistLibraryChecklistItemsChild_CreateEntity
    intent: Add a checklist item to a checklist library
    question: How do I add a new task to a checklist library?
  - id: ChecklistLibraryChecklistItemsChild_PatchEntity
    intent: Change a checklist item
    question: Can I mark a checklist item as important without replacing it?
  - id: ChecklistLibraryChecklistItemsChild_QueryItem
    intent: Get one checklist item
    question: What is the name and position of a specific checklist item?
  - id: ChecklistLibraryChecklistItemsChild_DeleteEntity
    intent: Delete a checklist item
    question: How do I remove a task from a checklist library?
  - id: ChecklistLibraryChecklistItemsChild_QueryEntityInformation
    intent: Get checklist item metadata
    question: What metadata does a checklist item record have?
  - id: ChecklistLibraryChecklistItemsChild_QueryFieldDefinitions
    intent: List checklist item fields
    question: Which fields can I set on a checklist item?
  phrasing_ops: 9
  slug: kaseya-checklistlibrarychecklistitemschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ClassificationIcons API from Kaseya — 6 operation(s) for classificationicons.
  name: Kaseya Classification Icons API
  phrasing_intents:
  - id: ClassificationIcons_UrlParameterQuery
    intent: Search classification icons by name
    question: How do I find the icon for a classification by its name?
  - id: ClassificationIcons_Query
    intent: Query classification icons with a POST body
    question: Can I filter classification icons with a POST body query?
  - id: ClassificationIcons_QueryItem
    intent: Get one classification icon
    question: How do I look up a single classification icon by ID?
  - id: ClassificationIcons_UrlParameterQueryCount
    intent: Count classification icons by name
    question: How many classification icons match a given name?
  - id: ClassificationIcons_QueryCount
    intent: Count classification icons
    question: How many classification icons are set up in my account?
  - id: ClassificationIcons_QueryEntityInformation
    intent: Get classification icons entity information
    question: What does the classification icons entity look like in my account?
  - id: ClassificationIcons_QueryFieldDefinitions
    intent: List classification icons field definitions
    question: What are the standard field definitions on classification icons?
  - id: ClassificationIcons_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for classification icons
    question: Which user-defined fields exist on classification icons?
  phrasing_ops: 8
  slug: kaseya-classificationicons-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ClientPortalUsers API from Kaseya — 7 operation(s) for clientportalusers.
  name: Kaseya Client Portal Users API
  phrasing_intents:
  - id: ClientPortalUsers_UrlParameterQuery
    intent: Find client portal users by search term
    question: How do I find the portal user for a contact by name?
  - id: ClientPortalUsers_Query
    intent: Query client portal users with a filter
    question: Can I filter portal users by a condition and page through the results?
  - id: ClientPortalUsers_QueryItem
    intent: Get one client portal user
    question: How do I look up a single portal user by ID?
  - id: ClientPortalUsers_UrlParameterQueryCount
    intent: Count client portal users by search term
    question: How many portal users match a given name?
  - id: ClientPortalUsers_QueryCount
    intent: Count portal users matching a filter
    question: Can I count portal users that match a filter without fetching them?
  - id: ClientPortalUsers_UpdateEntity
    intent: Update a client portal user
    question: How do I deactivate a client portal user's access?
  - id: ClientPortalUsers_CreateEntity
    intent: Create a client portal user
    question: How do I give a customer portal access to a contact?
  - id: ClientPortalUsers_PatchEntity
    intent: Patch a client portal user
    question: Can I change just the password of a client portal user without a full update?
  phrasing_ops: 11
  slug: kaseya-clientportalusers-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The ColorsLookup API from Kaseya — 1 operation(s) for colorslookup.
  name: Kaseya Colors Lookup API
  phrasing_intents:
  - id: GetColorsLookup
    intent: Look up color codes for a module
    question: What color codes are used for a given module?
  phrasing_ops: 1
  slug: kaseya-colorslookup-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ComanagedAssociations API from Kaseya — 7 operation(s) for comanagedassociations.
  name: Kaseya Comanaged Associations API
  phrasing_intents:
  - id: ComanagedAssociations_UrlParameterQuery
    intent: Search co-managed associations by URL
    question: How do I find co-managed associations matching a search string?
  - id: ComanagedAssociations_Query
    intent: Query co-managed associations
    question: Can I filter co-managed associations with a POST query?
  - id: ComanagedAssociations_QueryItem
    intent: Get a co-managed association
    question: How do I look up one co-managed association by ID?
  - id: ComanagedAssociations_DeleteEntity
    intent: Delete a co-managed association
    question: How do I remove a co-managed association?
  - id: ComanagedAssociations_UrlParameterQueryCount
    intent: Count co-managed associations by URL
    question: How many co-managed associations match a search?
  - id: ComanagedAssociations_QueryCount
    intent: Count co-managed associations
    question: How many co-managed associations are set up for a business?
  - id: ComanagedAssociations_UpdateEntity
    intent: Update a co-managed association
    question: How do I set a co-managed association as primary?
  - id: ComanagedAssociations_CreateEntity
    intent: Create a co-managed association
    question: How do I add a co-managed association?
  phrasing_ops: 12
  slug: kaseya-comanagedassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Companies API from Kaseya — 7 operation(s) for companies.
  name: Kaseya Companies API
  phrasing_intents:
  - id: Companies_UrlParameterQuery
    intent: Search companies with a URL query
    question: How do I find a company by name using a GET search query?
  - id: Companies_Query
    intent: Search companies with a POST body
    question: Can I search companies with a filter in a POST body?
  - id: Companies_QueryItem
    intent: Get one company
    question: How do I look up a single company by ID?
  - id: Companies_UrlParameterQueryCount
    intent: Count companies with a URL query
    question: How many companies match a name in a URL query?
  - id: Companies_QueryCount
    intent: Count companies with a POST body
    question: Can I count companies that match a filter in a POST body?
  - id: Companies_UpdateEntity
    intent: Update a company record
    question: How do I change a company's address or phone number?
  - id: Companies_CreateEntity
    intent: Create a company record
    question: How do I add a new company to the database?
  - id: Companies_PatchEntity
    intent: Patch a company record
    question: Can I change just a company's phone number without resending everything?
  phrasing_ops: 11
  slug: kaseya-companies-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyAlerts API from Kaseya — 6 operation(s) for companyalerts.
  name: Kaseya Company Alerts API
  phrasing_intents:
  - id: CompanyAlerts_UrlParameterQuery
    intent: Search company alerts with a GET query
    question: How do I find company alerts matching a search string with a GET request?
  - id: CompanyAlerts_Query
    intent: Search company alerts with a POST body
    question: Can I search company alerts with a filter in a POST body?
  - id: CompanyAlerts_QueryItem
    intent: Get one company alert
    question: How do I look up a single company alert by ID?
  - id: CompanyAlerts_UrlParameterQueryCount
    intent: Count company alerts with a GET query
    question: How many company alerts match a search string?
  - id: CompanyAlerts_QueryCount
    intent: Count company alerts using a POST filter
    question: How many company alerts does a POST body filter match in Autotask?
  - id: CompanyAlerts_QueryEntityInformation
    intent: List company alert fields
    question: Which fields can I query on company alerts?
  - id: CompanyAlerts_QueryFieldDefinitions
    intent: Get company alert field definitions
    question: What data types and display names do the company alert fields have?
  - id: CompanyAlerts_QueryUserDefinedFieldDefinitions
    intent: Get user-defined field definitions for company alerts
    question: Which custom fields have been added to company alerts?
  phrasing_ops: 8
  slug: kaseya-companyalerts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyAlertsChild API from Kaseya — 5 operation(s) for companyalertschild.
  name: Kaseya Company Alerts Child API
  phrasing_intents:
  - id: CompanyAlertsChild_Query
    intent: List company alert records
    question: What alerts are recorded for a company?
  - id: CompanyAlertsChild_UpdateEntity
    intent: Replace a company alert record
    question: Can I overwrite a company alert record with new text?
  - id: CompanyAlertsChild_CreateEntity
    intent: Add a company alert record
    question: How do I add a new alert to a company?
  - id: CompanyAlertsChild_PatchEntity
    intent: Change a company alert record
    question: Can I change just the text of an existing company alert?
  - id: CompanyAlertsChild_QueryItem
    intent: Get one company alert record
    question: What text is in a specific company alert?
  - id: CompanyAlertsChild_DeleteEntity
    intent: Delete a company alert record
    question: Can I remove an alert from a company?
  - id: CompanyAlertsChild_QueryEntityInformation
    intent: Get company alert record information
    question: What record information does a company alert have?
  - id: CompanyAlertsChild_QueryFieldDefinitions
    intent: List company alert field definitions
    question: Which fields make up a company alert record?
  phrasing_ops: 9
  slug: kaseya-companyalertschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyAttachments API from Kaseya — 5 operation(s) for companyattachments.
  name: Kaseya Company Attachments API
  phrasing_intents:
  - id: CompanyAttachments_QueryEntityInformation
    intent: Get the company attachments entity definition
    question: What fields does the company attachments entity have?
  - id: CompanyAttachments_QueryFieldDefinitions
    intent: List company attachments field definitions
    question: What field names and types does company attachments support?
  - id: CompanyAttachments_UrlParameterQuery
    intent: Search company attachments by text
    question: How do I find company attachments that mention a word or phrase?
  - id: CompanyAttachments_Query
    intent: Query company attachments
    question: Which documents are attached to a company in Autotask?
  - id: CompanyAttachments_QueryItem
    intent: Get one company attachment
    question: How do I fetch a single company attachment by ID?
  - id: CompanyAttachments_UrlParameterQueryCount
    intent: Count company attachments matching text
    question: How many company attachments match a search phrase?
  - id: CompanyAttachments_QueryCount
    intent: Count company attachments matching a filter
    question: How many company attachments match a filter?
  phrasing_ops: 7
  slug: kaseya-companyattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyAttachmentsChild API from Kaseya — 2 operation(s) for companyattachmentschild.
  name: Kaseya Company Attachments Child API
  phrasing_intents:
  - id: CompanyAttachmentsChild_Query
    intent: List a company's attachments
    question: What files are attached to a company record?
  - id: CompanyAttachmentsChild_CreateEntity
    intent: Attach a file to a company
    question: How do I attach a file to a company record?
  - id: CompanyAttachmentsChild_QueryItem
    intent: Get one company attachment
    question: What are the details of a specific attachment on a company?
  - id: CompanyAttachmentsChild_DeleteEntity
    intent: Delete a company attachment
    question: How do I remove an attachment from a company?
  phrasing_ops: 4
  slug: kaseya-companyattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyContactsChild API from Kaseya — 5 operation(s) for companycontactschild.
  name: Kaseya Company Contacts Child API
  phrasing_intents:
  - id: CompanyContactsChild_Query
    intent: List contacts of a company
    question: How do I list all contacts for one company?
  - id: CompanyContactsChild_UpdateEntity
    intent: Replace a company contact record
    question: How do I overwrite a contact record under a company?
  - id: CompanyContactsChild_CreateEntity
    intent: Add a contact to a company
    question: How do I add a new contact to a company?
  - id: CompanyContactsChild_PatchEntity
    intent: Change fields of a company contact
    question: How do I change just a contact's phone number under a company?
  - id: CompanyContactsChild_QueryItem
    intent: Get one company contact
    question: How do I look up a single contact under a company?
  - id: CompanyContactsChild_DeleteEntity
    intent: Delete a company contact
    question: How do I remove a contact from a company?
  - id: CompanyContactsChild_QueryEntityInformation
    intent: Get company contact entity info
    question: What are the entity-level details for company contacts?
  - id: CompanyContactsChild_QueryFieldDefinitions
    intent: List fields of company contacts
    question: Which fields can I set on a company contact?
  phrasing_ops: 9
  slug: kaseya-companycontactschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyLocationsChild API from Kaseya — 5 operation(s) for companylocationschild.
  name: Kaseya Company Locations Child API
  phrasing_intents:
  - id: CompanyLocationsChild_Query
    intent: List a company's location records
    question: What locations are set up for one of my companies?
  - id: CompanyLocationsChild_UpdateEntity
    intent: Replace a company location record
    question: How do I overwrite a company location record with a full new record?
  - id: CompanyLocationsChild_CreateEntity
    intent: Create a company location record
    question: How do I add a new location to a company?
  - id: CompanyLocationsChild_PatchEntity
    intent: Update fields on a company location
    question: Can I change just the phone number on a company location?
  - id: CompanyLocationsChild_QueryItem
    intent: Get one company location
    question: What is the phone and address of a specific company location?
  - id: CompanyLocationsChild_DeleteEntity
    intent: Delete a company location
    question: How do I remove a location from a company?
  - id: CompanyLocationsChild_QueryEntityInformation
    intent: Get company location entity info
    question: What is the entity type and key for company locations?
  - id: CompanyLocationsChild_QueryFieldDefinitions
    intent: List fields on company locations
    question: Which fields can I set on a company location record?
  phrasing_ops: 9
  slug: kaseya-companylocationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyNoteAttachments API from Kaseya — 5 operation(s) for companynoteattachments.
  name: Kaseya Company Note Attachments API
  phrasing_intents:
  - id: CompanyNoteAttachments_QueryEntityInformation
    intent: Get company note attachment entity information
    question: What entity information is available for company note attachments in Autotask?
  - id: CompanyNoteAttachments_QueryFieldDefinitions
    intent: List company note attachment field definitions
    question: What fields are defined for company note attachments?
  - id: CompanyNoteAttachments_UrlParameterQuery
    intent: Search company note attachments by text
    question: How do I find note attachments mentioning a company name?
  - id: CompanyNoteAttachments_Query
    intent: Query company note attachments with a body filter
    question: Can I filter company note attachments with a JSON body filter?
  - id: CompanyNoteAttachments_QueryItem
    intent: Get one company note attachment
    question: How do I fetch a single company note attachment by ID?
  - id: CompanyNoteAttachments_UrlParameterQueryCount
    intent: Count company note attachments by text
    question: How many company note attachments mention a company name?
  - id: CompanyNoteAttachments_QueryCount
    intent: Count company note attachments
    question: How many company note attachments exist?
  phrasing_ops: 7
  slug: kaseya-companynoteattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyNoteAttachmentsChild API from Kaseya — 2 operation(s) for companynoteattachmentschild.
  name: Kaseya Company Note Attachments Child API
  phrasing_intents:
  - id: CompanyNoteAttachmentsChild_Query
    intent: List attachments on a company note
    question: Which files are attached to a company note?
  - id: CompanyNoteAttachmentsChild_CreateEntity
    intent: Attach a file to a company note
    question: How do I attach a file to a company note?
  - id: CompanyNoteAttachmentsChild_QueryItem
    intent: Get one attachment on a company note
    question: How do I download a single file attached to a note?
  - id: CompanyNoteAttachmentsChild_DeleteEntity
    intent: Remove an attachment from a company note
    question: How do I remove a file from a company note?
  phrasing_ops: 4
  slug: kaseya-companynoteattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyNotes API from Kaseya — 6 operation(s) for companynotes.
  name: Kaseya Company Notes API
  phrasing_intents:
  - id: CompanyNotes_UrlParameterQuery
    intent: Search company notes by keyword
    question: How do I find company notes that mention a customer's name?
  - id: CompanyNotes_Query
    intent: Search company notes with a POST body
    question: Can I filter company notes with a JSON body instead of a URL query?
  - id: CompanyNotes_QueryItem
    intent: Get a company note
    question: How do I read one company note by its ID?
  - id: CompanyNotes_UrlParameterQueryCount
    intent: Count company notes by keyword
    question: How many company notes mention a particular word?
  - id: CompanyNotes_QueryCount
    intent: Count company notes using a JSON filter
    question: How many company notes match a JSON filter body I post?
  - id: CompanyNotes_QueryEntityInformation
    intent: Get the company notes table
    question: What fields does the company notes table have?
  - id: CompanyNotes_QueryFieldDefinitions
    intent: List company notes standard fields
    question: Which standard fields make up a company note?
  - id: CompanyNotes_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions for company notes
    question: Which custom fields have been added to company notes?
  phrasing_ops: 8
  slug: kaseya-companynotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyNotesChild API from Kaseya — 5 operation(s) for companynoteschild.
  name: Kaseya Company Notes Child API
  phrasing_intents:
  - id: CompanyNotesChild_Query
    intent: List notes on a company
    question: What notes have been recorded on a company?
  - id: CompanyNotesChild_UpdateEntity
    intent: Replace a company note
    question: How do I overwrite a company note with new text?
  - id: CompanyNotesChild_CreateEntity
    intent: Add a note to a company
    question: How do I add a note to a company?
  - id: CompanyNotesChild_PatchEntity
    intent: Edit a company note
    question: How do I edit an existing note on a company?
  - id: CompanyNotesChild_QueryItem
    intent: Get one company note
    question: What does a specific note on a company say?
  - id: CompanyNotesChild_QueryEntityInformation
    intent: Get company notes metadata
    question: What metadata does the company notes entity have?
  - id: CompanyNotesChild_QueryFieldDefinitions
    intent: List fields of company notes
    question: Which fields make up a company note?
  - id: CompanyNotesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of company notes
    question: Which user-defined fields exist on company notes?
  phrasing_ops: 8
  slug: kaseya-companynoteschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanySiteConfigurations API from Kaseya — 6 operation(s) for companysiteconfigurations.
  name: Kaseya Company Site Configurations API
  phrasing_intents:
  - id: CompanySiteConfigurations_UrlParameterQuery
    intent: Search company site configurations by name
    question: How do I find the site configuration for a company by name?
  - id: CompanySiteConfigurations_Query
    intent: Query company site configurations with a POST body
    question: Can I filter company site configurations with a POST body query?
  - id: CompanySiteConfigurations_QueryItem
    intent: Get one company site configuration
    question: How do I look up a single company site configuration by ID?
  - id: CompanySiteConfigurations_UrlParameterQueryCount
    intent: Count company site configurations by name
    question: How many company site configurations match a search term?
  - id: CompanySiteConfigurations_QueryCount
    intent: Count site configurations with a POST query
    question: How many company site configurations does a JSON filter in a POST body match?
  - id: CompanySiteConfigurations_QueryEntityInformation
    intent: Get company site configuration entity info
    question: What does the entity information for company site configurations tell me about the entity?
  - id: CompanySiteConfigurations_QueryFieldDefinitions
    intent: List standard fields on company site configs
    question: Which standard fields make up a company site configuration record?
  - id: CompanySiteConfigurations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on company site configs
    question: What user-defined fields exist on company site configurations?
  phrasing_ops: 8
  slug: kaseya-companysiteconfigurations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanySiteConfigurationsChild API from Kaseya — 5 operation(s) for companysiteconfigurationschild.
  name: Kaseya Company Site Configurations Child API
  phrasing_intents:
  - id: CompanySiteConfigurationsChild_Query
    intent: List site configurations for a company
    question: What site configurations are set up for a company?
  - id: CompanySiteConfigurationsChild_UpdateEntity
    intent: Replace a company's site configuration
    question: How do I update the site configuration for a company's service location in Autotask?
  - id: CompanySiteConfigurationsChild_PatchEntity
    intent: Patch company site configurations for a location
    question: Can I partially update only the user-defined fields of a company site?
  - id: CompanySiteConfigurationsChild_QueryItem
    intent: Get one company site configuration
    question: What location name is set on a specific site of a company?
  - id: CompanySiteConfigurationsChild_QueryEntityInformation
    intent: Get metadata about site configurations
    question: What entity information is available for a company's site configurations?
  - id: CompanySiteConfigurationsChild_QueryFieldDefinitions
    intent: List fields available for site configurations
    question: Which fields can I use when setting up a company's site configurations?
  - id: CompanySiteConfigurationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for site configurations
    question: What user-defined fields can I set on a company's site configurations?
  phrasing_ops: 7
  slug: kaseya-companysiteconfigurationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyTeams API from Kaseya — 6 operation(s) for companyteams.
  name: Kaseya Company Teams API
  phrasing_intents:
  - id: CompanyTeams_UrlParameterQuery
    intent: Search company teams by name
    question: Can I find company teams by searching a name?
  - id: CompanyTeams_Query
    intent: Search company teams with a POST body
    question: Can I filter company teams with a POST body?
  - id: CompanyTeams_QueryItem
    intent: Get a company team
    question: Can I look up one company team by ID?
  - id: CompanyTeams_UrlParameterQueryCount
    intent: Count company teams by name
    question: How many company teams match a name?
  - id: CompanyTeams_QueryCount
    intent: Count company teams with a POST filter body
    question: How many company teams match a filter I send in a POST body?
  - id: CompanyTeams_QueryEntityInformation
    intent: Get company teams entity information
    question: What general entity information does the company teams endpoint expose?
  - id: CompanyTeams_QueryFieldDefinitions
    intent: List company teams field definitions
    question: What fields make up a company team record?
  - id: CompanyTeams_QueryUserDefinedFieldDefinitions
    intent: List company teams user-defined field definitions
    question: Which user-defined fields are set up on company teams?
  phrasing_ops: 8
  slug: kaseya-companyteams-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyTeamsChild API from Kaseya — 5 operation(s) for companyteamschild.
  name: Kaseya Company Teams Child API
  phrasing_intents:
  - id: CompanyTeamsChild_Query
    intent: List a company's teams
    question: Which teams are set up under a company?
  - id: CompanyTeamsChild_CreateEntity
    intent: Create a team under a company
    question: How do I add a new team to a company?
  - id: CompanyTeamsChild_QueryItem
    intent: Get one team under a company
    question: What are the details of a specific team?
  - id: CompanyTeamsChild_DeleteEntity
    intent: Delete a team under a company
    question: How do I remove a team from a company?
  - id: CompanyTeamsChild_QueryEntityInformation
    intent: Get the team entity definition
    question: What fields does the team entity have?
  - id: CompanyTeamsChild_QueryFieldDefinitions
    intent: List the team entity fields
    question: Which fields are defined on the team entity?
  - id: CompanyTeamsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined team fields
    question: What user-defined fields exist on the team entity?
  phrasing_ops: 7
  slug: kaseya-companyteamschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyToDos API from Kaseya — 6 operation(s) for companytodos.
  name: Kaseya Company To Dos API
  phrasing_intents:
  - id: CompanyToDos_UrlParameterQuery
    intent: Search company to-do items with a query string
    question: How do I find company to-do items by a search term in the URL?
  - id: CompanyToDos_Query
    intent: Search company to-dos with a POST body
    question: Can I search company to-do items with a filter in a POST body?
  - id: CompanyToDos_QueryItem
    intent: Get one company to-do item
    question: How do I look up a single company to-do item by ID?
  - id: CompanyToDos_UrlParameterQueryCount
    intent: Count company to-dos matching a query string
    question: How many company to-do items match a search term in the URL?
  - id: CompanyToDos_QueryCount
    intent: Count company to-dos with a filter body
    question: How many company to-dos match a filter I send in the request body?
  - id: CompanyToDos_QueryEntityInformation
    intent: Get the company to-do entity overview
    question: What does the company to-do entity support in Autotask PSA?
  - id: CompanyToDos_QueryFieldDefinitions
    intent: List standard company to-do field definitions
    question: What are the standard fields on company to-dos and their data types?
  - id: CompanyToDos_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions for company to-dos
    question: Which user-defined fields have been added to company to-dos?
  phrasing_ops: 8
  slug: kaseya-companytodos-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyToDosChild API from Kaseya — 5 operation(s) for companytodoschild.
  name: Kaseya Company To Dos Child API
  phrasing_intents:
  - id: CompanyToDosChild_Query
    intent: List a company's to-do items
    question: What to-do items are open for a customer?
  - id: CompanyToDosChild_UpdateEntity
    intent: Replace a company to-do item
    question: Can I overwrite a to-do item's description and assignee?
  - id: CompanyToDosChild_CreateEntity
    intent: Add a to-do item to a company
    question: How do I add a follow-up to-do for a customer?
  - id: CompanyToDosChild_PatchEntity
    intent: Change fields on a company to-do
    question: Can I change just the assignee of an existing to-do?
  - id: CompanyToDosChild_QueryItem
    intent: Get one company to-do item
    question: What are the details of a specific to-do on a company?
  - id: CompanyToDosChild_DeleteEntity
    intent: Delete a company to-do item
    question: Can I remove a to-do from a customer?
  - id: CompanyToDosChild_QueryEntityInformation
    intent: Get the to-do entity definition
    question: What fields does a company to-do item have?
  - id: CompanyToDosChild_QueryFieldDefinitions
    intent: List fields on the to-do entity
    question: Which fields can I set on a company to-do?
  phrasing_ops: 9
  slug: kaseya-companytodoschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyWebhookExcludedResources API from Kaseya — 6 operation(s) for companywebhookexcludedresources.
  name: Kaseya Company Webhook Excluded Resources API
  phrasing_intents:
  - id: CompanyWebhookExcludedResources_UrlParameterQuery
    intent: Search excluded resources by URL parameter
    question: How do I find which resources are excluded from company webhooks using a URL search?
  - id: CompanyWebhookExcludedResources_Query
    intent: Query excluded resources with a POST body
    question: Can I filter excluded resources with a POST body query?
  - id: CompanyWebhookExcludedResources_QueryItem
    intent: Get one excluded resource
    question: How do I look up a single excluded resource by ID?
  - id: CompanyWebhookExcludedResources_UrlParameterQueryCount
    intent: Count excluded resources by URL parameter
    question: How many resources are excluded from company webhooks for a given URL search?
  - id: CompanyWebhookExcludedResources_QueryCount
    intent: Count excluded resources with a POST body
    question: Can I count excluded resources using a POST body filter?
  - id: CompanyWebhookExcludedResources_QueryEntityInformation
    intent: Get excluded resources entity info
    question: Which entities and fields are available for company webhook exclusion?
  - id: CompanyWebhookExcludedResources_QueryFieldDefinitions
    intent: List field definitions for webhook excluded resources
    question: What fields are defined for company webhook excluded resources?
  - id: CompanyWebhookExcludedResources_QueryUserDefinedFieldDefinitions
    intent: Get excluded resources user-defined fields
    question: Which user-defined fields can be excluded from company webhooks?
  phrasing_ops: 8
  slug: kaseya-companywebhookexcludedresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyWebhookExcludedResourcesChild API from Kaseya — 5 operation(s) for companywebhookexcludedresourceschild.
  name: Kaseya Company Webhook Excluded Resources Child API
  phrasing_intents:
  - id: CompanyWebhookExcludedResourcesChild_Query
    intent: List resources excluded from a company webhook
    question: Which resources are excluded from a company's webhooks?
  - id: CompanyWebhookExcludedResourcesChild_CreateEntity
    intent: Exclude a resource from a company webhook
    question: How do I stop a company webhook from firing for a particular resource?
  - id: CompanyWebhookExcludedResourcesChild_QueryItem
    intent: Get one excluded resource on a company webhook
    question: What is a specific resource excluded from a company webhook?
  - id: CompanyWebhookExcludedResourcesChild_DeleteEntity
    intent: Remove a resource from a company webhook's exclusions
    question: How do I re-enable a company webhook for a resource I excluded?
  - id: CompanyWebhookExcludedResourcesChild_QueryEntityInformation
    intent: Get excluded resource entity info for a company webhook
    question: What entity type do the excluded resources on a company webhook belong to?
  - id: CompanyWebhookExcludedResourcesChild_QueryFieldDefinitions
    intent: List fields of excluded resources on a company webhook
    question: Which fields are available on the excluded resources of a company webhook?
  - id: CompanyWebhookExcludedResourcesChild_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions for excluded resources
    question: Which custom fields are defined for the excluded resources of a company webhook?
  phrasing_ops: 7
  slug: kaseya-companywebhookexcludedresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyWebhookFields API from Kaseya — 6 operation(s) for companywebhookfields.
  name: Kaseya Company Webhook Fields API
  phrasing_intents:
  - id: CompanyWebhookFields_UrlParameterQuery
    intent: Search company webhook fields by URL parameter
    question: How do I find the company webhook fields that match a search term?
  - id: CompanyWebhookFields_Query
    intent: Query company webhook fields with a POST body
    question: Can I filter company webhook fields with a POST body query?
  - id: CompanyWebhookFields_QueryItem
    intent: Get one company webhook field
    question: How do I look up a single company webhook field by ID?
  - id: CompanyWebhookFields_UrlParameterQueryCount
    intent: Count company webhook fields by URL parameter
    question: How many company webhook fields match a search term?
  - id: CompanyWebhookFields_QueryCount
    intent: Count company webhook fields with a body filter
    question: How many company webhook fields does a JSON body filter match?
  - id: CompanyWebhookFields_QueryEntityInformation
    intent: Get company webhook fields entity information
    question: What does the company webhook fields entity schema look like?
  - id: CompanyWebhookFields_QueryFieldDefinitions
    intent: List company webhook field definitions
    question: What field definitions exist on the company webhook entity?
  - id: CompanyWebhookFields_QueryUserDefinedFieldDefinitions
    intent: List company webhook user-defined field definitions
    question: Which user-defined fields are available on company webhook fields?
  phrasing_ops: 8
  slug: kaseya-companywebhookfields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyWebhookFieldsChild API from Kaseya — 5 operation(s) for companywebhookfieldschild.
  name: Kaseya Company Webhook Fields Child API
  phrasing_intents:
  - id: CompanyWebhookFieldsChild_Query
    intent: List fields on a company webhook
    question: Which fields are configured on a company webhook?
  - id: CompanyWebhookFieldsChild_UpdateEntity
    intent: Replace a company webhook field
    question: How do I replace a field on a company webhook?
  - id: CompanyWebhookFieldsChild_CreateEntity
    intent: Add a field to a company webhook
    question: How do I add a new field to a company webhook?
  - id: CompanyWebhookFieldsChild_PatchEntity
    intent: Change a company webhook field
    question: How do I change whether a company webhook field is always displayed?
  - id: CompanyWebhookFieldsChild_QueryItem
    intent: Get one company webhook field
    question: What settings does one field on a company webhook have?
  - id: CompanyWebhookFieldsChild_DeleteEntity
    intent: Remove a field from a company webhook
    question: How do I remove a field from a company webhook?
  - id: CompanyWebhookFieldsChild_QueryEntityInformation
    intent: Get company webhook field metadata
    question: What metadata does the company webhook fields entity have?
  - id: CompanyWebhookFieldsChild_QueryFieldDefinitions
    intent: List all field definitions for a webhook
    question: Which field definitions are available for a company webhook?
  phrasing_ops: 9
  slug: kaseya-companywebhookfieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyWebhooks API from Kaseya — 7 operation(s) for companywebhooks.
  name: Kaseya Company Webhooks API
  phrasing_intents:
  - id: CompanyWebhooks_UrlParameterQuery
    intent: Search company webhooks by URL parameter
    question: Can I find company webhooks matching a URL search term?
  - id: CompanyWebhooks_Query
    intent: Query company webhooks with a filter
    question: Can I filter company webhooks by a condition?
  - id: CompanyWebhooks_QueryItem
    intent: Get one company webhook
    question: Can I look up a single company webhook by ID?
  - id: CompanyWebhooks_DeleteEntity
    intent: Delete a company webhook
    question: Can I remove a company webhook?
  - id: CompanyWebhooks_UrlParameterQueryCount
    intent: Count company webhooks by URL parameter
    question: How many company webhooks match a URL search term?
  - id: CompanyWebhooks_QueryCount
    intent: Count company webhooks with a request body filter
    question: How many company webhooks are there in total across my account?
  - id: CompanyWebhooks_UpdateEntity
    intent: Update a company webhook
    question: Can I change the URL or email on a company webhook?
  - id: CompanyWebhooks_CreateEntity
    intent: Create a company webhook
    question: How do I register a new webhook URL for company events?
  phrasing_ops: 12
  slug: kaseya-companywebhooks-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyWebhookUdfFields API from Kaseya — 6 operation(s) for companywebhookudffields.
  name: Kaseya Company Webhook Udf Fields API
  phrasing_intents:
  - id: CompanyWebhookUdfFields_UrlParameterQuery
    intent: Search company webhook UDF fields by name
    question: How do I find the company webhook user-defined fields that match a name?
  - id: CompanyWebhookUdfFields_Query
    intent: Query company webhook UDF fields with a body filter
    question: Can I filter company webhook UDF fields with a JSON body filter?
  - id: CompanyWebhookUdfFields_QueryItem
    intent: Get one company webhook UDF field
    question: How do I look up a single company webhook user-defined field by ID?
  - id: CompanyWebhookUdfFields_UrlParameterQueryCount
    intent: Count company webhook UDF fields by name
    question: How many company webhook user-defined fields match a name?
  - id: CompanyWebhookUdfFields_QueryCount
    intent: Count company webhook user field records
    question: How many company user field values are stored for a given company?
  - id: CompanyWebhookUdfFields_QueryEntityInformation
    intent: Get company webhook UDF entity information
    question: What entity information does Autotask expose for company webhook UDF fields?
  - id: CompanyWebhookUdfFields_QueryFieldDefinitions
    intent: List company webhook UDF field definitions
    question: Which fields are available on company webhook UDF records?
  - id: CompanyWebhookUdfFields_QueryUserDefinedFieldDefinitions
    intent: List company webhook UDF fields for a company
    question: Which user-defined fields are configured on a company's webhook records?
  phrasing_ops: 8
  slug: kaseya-companywebhookudffields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The CompanyWebhookUdfFieldsChild API from Kaseya — 5 operation(s) for companywebhookudffieldschild.
  name: Kaseya Company Webhook Udf Fields Child API
  phrasing_intents:
  - id: CompanyWebhookUdfFieldsChild_Query
    intent: List fields on a company webhook
    question: Which fields are configured on a company webhook?
  - id: CompanyWebhookUdfFieldsChild_UpdateEntity
    intent: Replace a company webhook field
    question: How do I overwrite a field on a company webhook?
  - id: CompanyWebhookUdfFieldsChild_CreateEntity
    intent: Add a field to a company webhook
    question: How do I add a new field to a company webhook?
  - id: CompanyWebhookUdfFieldsChild_PatchEntity
    intent: Change a company webhook field
    question: How do I change whether a company webhook field is displayed?
  - id: CompanyWebhookUdfFieldsChild_QueryItem
    intent: Get one company webhook field
    question: What is the definition of a single company webhook field?
  - id: CompanyWebhookUdfFieldsChild_DeleteEntity
    intent: Remove a company webhook field
    question: How do I remove a field from a company webhook?
  - id: CompanyWebhookUdfFieldsChild_QueryEntityInformation
    intent: Get company webhook field metadata
    question: What metadata does the company webhook field entity have?
  - id: CompanyWebhookUdfFieldsChild_QueryFieldDefinitions
    intent: List all fields on a company webhook
    question: Which fields can be subscribed to on a company webhook?
  phrasing_ops: 9
  slug: kaseya-companywebhookudffieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemAttachments API from Kaseya — 5 operation(s) for configurationitemattachments.
  name: Kaseya Configuration Item Attachments API
  phrasing_intents:
  - id: ConfigurationItemAttachments_QueryEntityInformation
    intent: Get the entity info for configuration item attachments
    question: What is an attachment on a configuration item in PSA?
  - id: ConfigurationItemAttachments_QueryFieldDefinitions
    intent: Get field definitions for configuration item attachments
    question: What fields make up a configuration item attachment?
  - id: ConfigurationItemAttachments_UrlParameterQuery
    intent: Search configuration item attachments
    question: How do I find configuration item attachments by a search term?
  - id: ConfigurationItemAttachments_Query
    intent: Query configuration item attachments
    question: Can I query configuration item attachments with a filter?
  - id: ConfigurationItemAttachments_QueryItem
    intent: Get one configuration item attachment
    question: How do I fetch a single configuration item attachment by ID?
  - id: ConfigurationItemAttachments_UrlParameterQueryCount
    intent: Count configuration item attachments
    question: How many configuration item attachments match a search?
  - id: ConfigurationItemAttachments_QueryCount
    intent: Count attachments matching a request-body filter
    question: How many configuration item attachments match a filter I post in the request body?
  phrasing_ops: 7
  slug: kaseya-configurationitemattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemAttachmentsChild API from Kaseya — 2 operation(s) for configurationitemattachmentschild.
  name: Kaseya Configuration Item Attachments Child API
  phrasing_intents:
  - id: ConfigurationItemAttachmentsChild_Query
    intent: List attachments on a configuration item
    question: What files are attached to a configuration item?
  - id: ConfigurationItemAttachmentsChild_CreateEntity
    intent: Attach a file to a configuration item
    question: How do I attach a file to a configuration item?
  - id: ConfigurationItemAttachmentsChild_QueryItem
    intent: Get one attachment on a configuration item
    question: How do I read a single attachment on a configuration item?
  - id: ConfigurationItemAttachmentsChild_DeleteEntity
    intent: Delete an attachment from a configuration item
    question: How do I remove a file from a configuration item?
  phrasing_ops: 4
  slug: kaseya-configurationitemattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemBillingProductAssociations API from Kaseya — 6 operation(s) for configurationitembillingproductassociations.
  name: Kaseya Configuration Item Billing Product Associations API
  phrasing_intents:
  - id: ConfigurationItemBillingProductAssociations_UrlParameterQuery
    intent: Search configuration item billing product associations
    question: Which billing products are associated with a given configuration item?
  - id: ConfigurationItemBillingProductAssociations_Query
    intent: Query configuration item billing product associations
    question: How do I filter configuration item billing product associations with a POST body?
  - id: ConfigurationItemBillingProductAssociations_QueryItem
    intent: Get one configuration item billing product association
    question: What billing product is linked to a specific configuration item?
  - id: ConfigurationItemBillingProductAssociations_UrlParameterQueryCount
    intent: Count configuration item billing product associations
    question: How many configuration item billing product associations match a filter?
  - id: ConfigurationItemBillingProductAssociations_QueryCount
    intent: Count billing product associations by POST filter
    question: What's the total number of configuration item billing product associations that meet my criteria?
  - id: ConfigurationItemBillingProductAssociations_QueryEntityInformation
    intent: Get entity information for billing product associations
    question: What kind of record is a configuration item billing product association?
  - id: ConfigurationItemBillingProductAssociations_QueryFieldDefinitions
    intent: List fields of the billing product association entity
    question: Which fields make up a billing product association?
  - id: ConfigurationItemBillingProductAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for billing product associations
    question: What user-defined fields exist on billing product associations?
  phrasing_ops: 8
  slug: kaseya-configurationitembillingproductassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemBillingProductAssociationsChild API from Kaseya — 5 operation(s) for configurationitembillingproductassociationschild.
  name: Kaseya Configuration Item Billing Product Associations Child API
  phrasing_intents:
  - id: ConfigurationItemBillingProductAssociationsChild_Query
    intent: List billing product associations for a configuration item
    question: Which billing products are associated with a configuration item?
  - id: ConfigurationItemBillingProductAssociationsChild_UpdateEntity
    intent: Replace a billing product association
    question: How do I replace a billing product association on a configuration item?
  - id: ConfigurationItemBillingProductAssociationsChild_CreateEntity
    intent: Add a billing product association
    question: How do I associate a billing product with a configuration item?
  - id: ConfigurationItemBillingProductAssociationsChild_PatchEntity
    intent: Change a billing product association
    question: Can I change the billing product on an existing association?
  - id: ConfigurationItemBillingProductAssociationsChild_QueryItem
    intent: Get one billing product association
    question: What billing product is linked to a specific association on a configuration item?
  - id: ConfigurationItemBillingProductAssociationsChild_DeleteEntity
    intent: Remove a billing product association
    question: How do I remove a billing product association from a configuration item?
  - id: ConfigurationItemBillingProductAssociationsChild_QueryEntityInformation
    intent: Get billing product association metadata
    question: What metadata does the billing product association entity have?
  - id: ConfigurationItemBillingProductAssociationsChild_QueryFieldDefinitions
    intent: List billing product association fields
    question: Which fields does a billing product association record have?
  phrasing_ops: 9
  slug: kaseya-configurationitembillingproductassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemCategories API from Kaseya — 7 operation(s) for configurationitemcategories.
  name: Kaseya Configuration Item Categories API
  phrasing_intents:
  - id: ConfigurationItemCategories_UrlParameterQuery
    intent: Search configuration item categories by name
    question: How do I find configuration item categories whose name matches a keyword?
  - id: ConfigurationItemCategories_Query
    intent: Query configuration item categories with a filter
    question: Can I filter configuration item categories with a query body filter?
  - id: ConfigurationItemCategories_QueryItem
    intent: Get a configuration item category
    question: How do I look up one configuration item category by ID?
  - id: ConfigurationItemCategories_UrlParameterQueryCount
    intent: Count configuration item categories by name
    question: How many configuration item categories match a keyword?
  - id: ConfigurationItemCategories_QueryCount
    intent: Count categories using a JSON query body
    question: How many configuration item categories match a JSON filter sent in a POST body?
  - id: ConfigurationItemCategories_UpdateEntity
    intent: Replace a configuration item category
    question: How do I rename or deactivate a configuration item category?
  - id: ConfigurationItemCategories_CreateEntity
    intent: Create a configuration item category
    question: How do I add a new configuration item category?
  - id: ConfigurationItemCategories_PatchEntity
    intent: Update a configuration item category
    question: How do I rename an item category?
  phrasing_ops: 11
  slug: kaseya-configurationitemcategories-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemCategoryUdfAssociations API from Kaseya — 6 operation(s) for configurationitemcategoryudfassociations.
  name: Kaseya Configuration Item Category Udf Associations API
  phrasing_intents:
  - id: ConfigurationItemCategoryUdfAssociations_UrlParameterQuery
    intent: Search configuration item category UDF associations by name
    question: How do I find configuration item category UDF associations by searching a name?
  - id: ConfigurationItemCategoryUdfAssociations_Query
    intent: List configuration item category to UDF associations
    question: Which user-defined fields are associated with each configuration item category?
  - id: ConfigurationItemCategoryUdfAssociations_QueryItem
    intent: Get one configuration item category UDF association
    question: How do I read a single configuration item category UDF association by ID?
  - id: ConfigurationItemCategoryUdfAssociations_UrlParameterQueryCount
    intent: Count configuration item category UDF associations by name
    question: How many configuration item category UDF associations match a search term?
  - id: ConfigurationItemCategoryUdfAssociations_QueryCount
    intent: Count category UDF associations by filter
    question: How many category-to-UDF associations match a JSON filter in a count query?
  - id: ConfigurationItemCategoryUdfAssociations_QueryEntityInformation
    intent: Get entity information for UDF associations
    question: What entity information does the category UDF association entity expose?
  - id: ConfigurationItemCategoryUdfAssociations_QueryFieldDefinitions
    intent: List fields of the UDF association entity
    question: What field names and types make up a configuration item category UDF association?
  - id: ConfigurationItemCategoryUdfAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on the association entity
    question: Which user-defined fields are defined on the configuration item category UDF association entity?
  phrasing_ops: 8
  slug: kaseya-configurationitemcategoryudfassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemCategoryUdfAssociationsChild API from Kaseya — 5 operation(s) for configurationitemcategoryudfassociationschild.
  name: Kaseya Configuration Item Category Udf Associations Child API
  phrasing_intents:
  - id: ConfigurationItemCategoryUdfAssociationsChild_Query
    intent: List UDF associations for a config item category
    question: Which user-defined fields are required on a configuration item category?
  - id: ConfigurationItemCategoryUdfAssociationsChild_UpdateEntity
    intent: Replace a UDF association on a category
    question: How do I make a user-defined field required on a category?
  - id: ConfigurationItemCategoryUdfAssociationsChild_CreateEntity
    intent: Add a UDF association to a category
    question: How do I attach a user-defined field to a configuration item category?
  - id: ConfigurationItemCategoryUdfAssociationsChild_PatchEntity
    intent: Change a UDF association on a category
    question: Can I make an existing UDF association required without replacing it?
  - id: ConfigurationItemCategoryUdfAssociationsChild_QueryItem
    intent: Get one UDF association on a category
    question: What user-defined field and required setting does one association have?
  - id: ConfigurationItemCategoryUdfAssociationsChild_DeleteEntity
    intent: Remove a UDF association from a category
    question: How do I remove a user-defined field from a configuration item category?
  - id: ConfigurationItemCategoryUdfAssociationsChild_QueryEntityInformation
    intent: Get UDF association metadata for a category
    question: What does the UDF associations entity look like for a category?
  - id: ConfigurationItemCategoryUdfAssociationsChild_QueryFieldDefinitions
    intent: List field definitions for UDF associations
    question: Which field definitions can I use for UDF associations on a category?
  phrasing_ops: 9
  slug: kaseya-configurationitemcategoryudfassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemDnsRecords API from Kaseya — 6 operation(s) for configurationitemdnsrecords.
  name: Kaseya Configuration Item Dns Records API
  phrasing_intents:
  - id: ConfigurationItemDnsRecords_UrlParameterQuery
    intent: Search DNS records by URL parameters
    question: How do I find DNS records using a search term in the URL?
  - id: ConfigurationItemDnsRecords_Query
    intent: Search DNS records with a POST body
    question: Can I send a DNS record search filter in a POST body?
  - id: ConfigurationItemDnsRecords_QueryItem
    intent: Get one DNS record
    question: How do I look up a single DNS record by ID?
  - id: ConfigurationItemDnsRecords_UrlParameterQueryCount
    intent: Count DNS records by URL parameters
    question: How many DNS records match a search term?
  - id: ConfigurationItemDnsRecords_QueryCount
    intent: Count DNS records on configuration items
    question: How many DNS records are configured on configuration items?
  - id: ConfigurationItemDnsRecords_QueryEntityInformation
    intent: Get DNS record entity info for config items
    question: What are the basic entity details for configuration item DNS records, like whether they can be created or queried?
  - id: ConfigurationItemDnsRecords_QueryFieldDefinitions
    intent: List standard fields on config item DNS records
    question: Which standard fields make up a configuration item DNS record?
  - id: ConfigurationItemDnsRecords_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on DNS records
    question: What custom fields are on configuration item DNS records?
  phrasing_ops: 8
  slug: kaseya-configurationitemdnsrecords-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemDnsRecordsChild API from Kaseya — 5 operation(s) for configurationitemdnsrecordschild.
  name: Kaseya Configuration Item Dns Records Child API
  phrasing_intents:
  - id: ConfigurationItemDnsRecordsChild_Query
    intent: List DNS records of a configuration item
    question: What DNS records are configured for a device's configuration item?
  - id: ConfigurationItemDnsRecordsChild_QueryItem
    intent: Get one DNS record of a configuration item
    question: How do I read a single DNS record under a configuration item?
  - id: ConfigurationItemDnsRecordsChild_DeleteEntity
    intent: Delete a DNS record from a configuration item
    question: How do I remove a DNS record from a configuration item?
  - id: ConfigurationItemDnsRecordsChild_QueryEntityInformation
    intent: Get DNS record entity information
    question: What entity information is available for DNS records?
  - id: ConfigurationItemDnsRecordsChild_QueryFieldDefinitions
    intent: List DNS record field definitions
    question: Which fields make up a DNS record?
  - id: ConfigurationItemDnsRecordsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined DNS record fields
    question: What user-defined fields exist on DNS records?
  phrasing_ops: 6
  slug: kaseya-configurationitemdnsrecordschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemNoteAttachments API from Kaseya — 5 operation(s) for configurationitemnoteattachments.
  name: Kaseya Configuration Item Note Attachments API
  phrasing_intents:
  - id: ConfigurationItemNoteAttachments_QueryEntityInformation
    intent: Get configuration item note attachments metadata
    question: What is the metadata shape for configuration item note attachments?
  - id: ConfigurationItemNoteAttachments_QueryFieldDefinitions
    intent: List fields of note attachments on config items
    question: Can I see the field definitions for configuration item note attachments?
  - id: ConfigurationItemNoteAttachments_UrlParameterQuery
    intent: Search note attachments by text
    question: How do I find note attachments mentioning a word?
  - id: ConfigurationItemNoteAttachments_Query
    intent: Query note attachments with a body filter
    question: Can I filter note attachments with a JSON body?
  - id: ConfigurationItemNoteAttachments_QueryItem
    intent: Get a note attachment
    question: How do I fetch one note attachment by ID?
  - id: ConfigurationItemNoteAttachments_UrlParameterQueryCount
    intent: Count note attachments by text
    question: How many note attachments mention a word?
  - id: ConfigurationItemNoteAttachments_QueryCount
    intent: Count note attachments on configuration items
    question: How many note attachments exist for configuration items matching a filter?
  phrasing_ops: 7
  slug: kaseya-configurationitemnoteattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemNoteAttachmentsChild API from Kaseya — 2 operation(s) for configurationitemnoteattachmentschild.
  name: Kaseya Configuration Item Note Attachments Child API
  phrasing_intents:
  - id: ConfigurationItemNoteAttachmentsChild_Query
    intent: List attachments on a configuration item note
    question: What files are attached to a configuration item note?
  - id: ConfigurationItemNoteAttachmentsChild_CreateEntity
    intent: Attach a file to a configuration item note
    question: How do I attach a file to a configuration item note?
  - id: ConfigurationItemNoteAttachmentsChild_QueryItem
    intent: Get one attachment on a configuration item note
    question: Can I fetch a single attachment on a configuration item note?
  - id: ConfigurationItemNoteAttachmentsChild_DeleteEntity
    intent: Delete an attachment from a configuration item note
    question: How do I remove a file from a configuration item note?
  phrasing_ops: 4
  slug: kaseya-configurationitemnoteattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemNotes API from Kaseya — 6 operation(s) for configurationitemnotes.
  name: Kaseya Configuration Item Notes API
  phrasing_intents:
  - id: ConfigurationItemNotes_UrlParameterQuery
    intent: Search configuration item notes by text
    question: How do I find configuration item notes that mention a keyword?
  - id: ConfigurationItemNotes_Query
    intent: Search configuration item notes with a POST body
    question: Can I filter configuration item notes with a POST body filter?
  - id: ConfigurationItemNotes_QueryItem
    intent: Get one configuration item note
    question: How do I read a single configuration item note by ID?
  - id: ConfigurationItemNotes_UrlParameterQueryCount
    intent: Count configuration item notes by text
    question: How many configuration item notes mention a keyword?
  - id: ConfigurationItemNotes_QueryCount
    intent: Count configuration item notes by filter
    question: How many configuration item notes match a POST body filter?
  - id: ConfigurationItemNotes_QueryEntityInformation
    intent: Get configuration item notes entity information
    question: What does the configuration item notes entity support overall?
  - id: ConfigurationItemNotes_QueryFieldDefinitions
    intent: List configuration item note field definitions
    question: Which standard fields does a configuration item note have?
  - id: ConfigurationItemNotes_QueryUserDefinedFieldDefinitions
    intent: List configuration item note user-defined fields
    question: Which custom user-defined fields exist for configuration item notes?
  phrasing_ops: 8
  slug: kaseya-configurationitemnotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemNotesChild API from Kaseya — 5 operation(s) for configurationitemnoteschild.
  name: Kaseya Configuration Item Notes Child API
  phrasing_intents:
  - id: ConfigurationItemNotesChild_Query
    intent: List notes on a configuration item
    question: What notes are attached to a configuration item?
  - id: ConfigurationItemNotesChild_UpdateEntity
    intent: Replace a configuration item note
    question: How do I overwrite an existing note on a configuration item?
  - id: ConfigurationItemNotesChild_CreateEntity
    intent: Add a note to a configuration item
    question: How do I add a note to a configuration item?
  - id: ConfigurationItemNotesChild_PatchEntity
    intent: Edit a configuration item note
    question: How do I edit an existing note on a configuration item?
  - id: ConfigurationItemNotesChild_QueryItem
    intent: Get one configuration item note
    question: How do I read a single note on a configuration item?
  - id: ConfigurationItemNotesChild_QueryEntityInformation
    intent: Get configuration item notes metadata
    question: What metadata does the configuration item notes entity have?
  - id: ConfigurationItemNotesChild_QueryFieldDefinitions
    intent: List configuration item notes fields
    question: Which fields does a configuration item note record have?
  - id: ConfigurationItemNotesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on configuration item notes
    question: Which user-defined fields exist on configuration item notes?
  phrasing_ops: 8
  slug: kaseya-configurationitemnoteschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemRelatedItems API from Kaseya — 6 operation(s) for configurationitemrelateditems.
  name: Kaseya Configuration Item Related Items API
  phrasing_intents:
  - id: ConfigurationItemRelatedItems_UrlParameterQuery
    intent: Search configuration item related items by keyword
    question: How do I find related items for a configuration item by keyword?
  - id: ConfigurationItemRelatedItems_Query
    intent: Search configuration item related items with a POST body
    question: Can I filter related items with a POST body filter?
  - id: ConfigurationItemRelatedItems_QueryItem
    intent: Get one configuration item related item
    question: How do I look up a single related item by ID?
  - id: ConfigurationItemRelatedItems_UrlParameterQueryCount
    intent: Count configuration item related items by keyword
    question: How many related items match a keyword?
  - id: ConfigurationItemRelatedItems_QueryCount
    intent: Count configuration item related items with a POST body
    question: Can I count related items using a POST body filter?
  - id: ConfigurationItemRelatedItems_QueryEntityInformation
    intent: Look up configuration item related items
    question: What does the related items entity look like for configuration items?
  - id: ConfigurationItemRelatedItems_QueryFieldDefinitions
    intent: List fields on related items
    question: Which fields are available on configuration item related items?
  - id: ConfigurationItemRelatedItems_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on related items
    question: What custom fields exist on configuration item related items?
  phrasing_ops: 8
  slug: kaseya-configurationitemrelateditems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemRelatedItemsChild API from Kaseya — 5 operation(s) for configurationitemrelateditemschild.
  name: Kaseya Configuration Item Related Items Child API
  phrasing_intents:
  - id: ConfigurationItemRelatedItemsChild_Query
    intent: List related items of a configuration item
    question: Which configuration items are related to a given parent item?
  - id: ConfigurationItemRelatedItemsChild_CreateEntity
    intent: Link a configuration item as related
    question: How do I link another configuration item as related to a parent?
  - id: ConfigurationItemRelatedItemsChild_QueryItem
    intent: Get one related item of a configuration item
    question: What does a specific related item on a configuration item contain?
  - id: ConfigurationItemRelatedItemsChild_DeleteEntity
    intent: Remove a related item from a configuration item
    question: How do I unlink a configuration item from a parent?
  - id: ConfigurationItemRelatedItemsChild_QueryEntityInformation
    intent: Get related-item entity metadata
    question: What entity type do related items on a configuration item belong to?
  - id: ConfigurationItemRelatedItemsChild_QueryFieldDefinitions
    intent: List fields of related items
    question: Which fields does a configuration item's related-item entity have?
  - id: ConfigurationItemRelatedItemsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of related items
    question: What user-defined fields exist on a configuration item's related-item entity?
  phrasing_ops: 7
  slug: kaseya-configurationitemrelateditemschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItems API from Kaseya — 7 operation(s) for configurationitems.
  name: Kaseya Configuration Items API
  phrasing_intents:
  - id: ConfigurationItems_UrlParameterQuery
    intent: Search configuration items by keyword
    question: How do I search configuration items by keyword over the API?
  - id: ConfigurationItems_Query
    intent: Search configuration items with a POST body
    question: Can I search configuration items with a filter in the request body?
  - id: ConfigurationItems_QueryItem
    intent: Get one configuration item
    question: How do I look up a single configuration item by ID?
  - id: ConfigurationItems_UrlParameterQueryCount
    intent: Count configuration items with a GET query
    question: How many configuration items match a text query?
  - id: ConfigurationItems_QueryCount
    intent: Count configuration items with a POST body
    question: Can I count configuration items with a filter in the request body?
  - id: ConfigurationItems_UpdateEntity
    intent: Update a configuration item
    question: How do I edit a device record in the PSA?
  - id: ConfigurationItems_CreateEntity
    intent: Add a configuration item
    question: How do I create a new configuration item for a server or device?
  - id: ConfigurationItems_PatchEntity
    intent: Update a configuration item
    question: How do I update a Datto device's storage or warranty details in a configuration item?
  phrasing_ops: 11
  slug: kaseya-configurationitems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemSslSubjectAlternativeNames API from Kaseya — 6 operation(s) for configurationitemsslsubjectalternativenames.
  name: Kaseya Configuration Item Ssl Subject Alternative Names API
  phrasing_intents:
  - id: ConfigurationItemSslSubjectAlternativeNames_UrlParameterQuery
    intent: Search SSL subject alternative names by URL parameter
    question: How do I find SSL subject alternative names matching a search string?
  - id: ConfigurationItemSslSubjectAlternativeNames_Query
    intent: Search SSL subject alternative names with a POST body
    question: Can I filter SSL subject alternative names with a POST body?
  - id: ConfigurationItemSslSubjectAlternativeNames_QueryItem
    intent: Get one SSL subject alternative name
    question: How do I look up a single subject alternative name by ID?
  - id: ConfigurationItemSslSubjectAlternativeNames_UrlParameterQueryCount
    intent: Count SSL subject alternative names by URL parameter
    question: How many SSL subject alternative names match a search string?
  - id: ConfigurationItemSslSubjectAlternativeNames_QueryCount
    intent: Count SSL subject alternative name records
    question: How many SSL subject alternative name records are configured?
  - id: ConfigurationItemSslSubjectAlternativeNames_QueryEntityInformation
    intent: Get SSL SAN entity information
    question: What general metadata does the SSL subject alternative name entity expose in Autotask?
  - id: ConfigurationItemSslSubjectAlternativeNames_QueryFieldDefinitions
    intent: List standard fields of SSL SANs
    question: Which standard fields are defined on SSL subject alternative name records?
  - id: ConfigurationItemSslSubjectAlternativeNames_QueryUserDefinedFieldDefinitions
    intent: List custom fields of SSL SANs
    question: Which user-defined fields exist on SSL subject alternative names?
  phrasing_ops: 8
  slug: kaseya-configurationitemsslsubjectalternativenames-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemSslSubjectAlternativeNamesChild API from Kaseya — 5 operation(s) for configurationitemsslsubjectalternativenameschild.
  name: Kaseya Configuration Item Ssl Subject Alternative Names Child API
  phrasing_intents:
  - id: ConfigurationItemSslSubjectAlternativeNamesChild_Query
    intent: List SSL subject alternative names of a configuration item
    question: What SSL subject alternative names are configured on a configuration item?
  - id: ConfigurationItemSslSubjectAlternativeNamesChild_QueryItem
    intent: Get one SSL subject alternative name
    question: How do I read a single SAN entry on a configuration item?
  - id: ConfigurationItemSslSubjectAlternativeNamesChild_DeleteEntity
    intent: Delete an SSL subject alternative name
    question: How do I remove a SAN entry from a configuration item?
  - id: ConfigurationItemSslSubjectAlternativeNamesChild_QueryEntityInformation
    intent: Get entity information for SSL subject alternative names
    question: What entity information is available for SSL subject alternative names?
  - id: ConfigurationItemSslSubjectAlternativeNamesChild_QueryFieldDefinitions
    intent: List field definitions of SSL subject alternative names
    question: Which fields make up an SSL subject alternative name record?
  - id: ConfigurationItemSslSubjectAlternativeNamesChild_QueryUserDefinedFieldDefinitions
    intent: List user defined fields on SSL SANs
    question: Which user defined fields can I set on SSL subject alternative names?
  phrasing_ops: 6
  slug: kaseya-configurationitemsslsubjectalternativenameschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemTypes API from Kaseya — 7 operation(s) for configurationitemtypes.
  name: Kaseya Configuration Item Types API
  phrasing_intents:
  - id: ConfigurationItemTypes_UrlParameterQuery
    intent: Search configuration item types by name
    question: How do I find configuration item types whose name matches a keyword?
  - id: ConfigurationItemTypes_Query
    intent: Query configuration item types with a filter
    question: Can I filter configuration item types with a filter expression?
  - id: ConfigurationItemTypes_QueryItem
    intent: Get one configuration item type
    question: How do I look up a single configuration item type by ID?
  - id: ConfigurationItemTypes_DeleteEntity
    intent: Delete a configuration item type
    question: How do I delete a configuration item type?
  - id: ConfigurationItemTypes_UrlParameterQueryCount
    intent: Count configuration item types by name
    question: How many configuration item types match a keyword?
  - id: ConfigurationItemTypes_QueryCount
    intent: Count configuration item types with a filter
    question: Can I count configuration item types that match a filter?
  - id: ConfigurationItemTypes_UpdateEntity
    intent: Update a configuration item type
    question: How do I rename an existing configuration item type?
  - id: ConfigurationItemTypes_CreateEntity
    intent: Create a configuration item type
    question: How do I add a new configuration item type?
  phrasing_ops: 12
  slug: kaseya-configurationitemtypes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemWebhookExcludedResources API from Kaseya — 6 operation(s) for configurationitemwebhookexcludedresources.
  name: Kaseya Configuration Item Webhook Excluded Resources API
  phrasing_intents:
  - id: ConfigurationItemWebhookExcludedResources_UrlParameterQuery
    intent: Search webhook-excluded resources by URL parameter
    question: Which configuration items are excluded from webhooks, searched by a URL parameter?
  - id: ConfigurationItemWebhookExcludedResources_Query
    intent: Query webhook-excluded resources with a POST body
    question: How do I filter webhook-excluded resources with a POST body query?
  - id: ConfigurationItemWebhookExcludedResources_QueryItem
    intent: Get one webhook-excluded resource
    question: What is the configuration of a single webhook-excluded resource?
  - id: ConfigurationItemWebhookExcludedResources_UrlParameterQueryCount
    intent: Count webhook-excluded resources by URL parameter
    question: How many configuration items are excluded from webhooks, counted by URL parameter?
  - id: ConfigurationItemWebhookExcludedResources_QueryCount
    intent: Count excluded resources for configuration item webhooks
    question: How many resources are excluded from the configuration item webhook?
  - id: ConfigurationItemWebhookExcludedResources_QueryEntityInformation
    intent: Get entity information for excluded resources
    question: What is the entity type of the webhook-excluded resources?
  - id: ConfigurationItemWebhookExcludedResources_QueryFieldDefinitions
    intent: List fields of excluded resources
    question: Which fields make up a configuration item webhook-excluded resource?
  - id: ConfigurationItemWebhookExcludedResources_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of excluded resources
    question: Which user-defined fields are available on webhook-excluded resources?
  phrasing_ops: 8
  slug: kaseya-configurationitemwebhookexcludedresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemWebhookExcludedResourcesChild API from Kaseya — 5 operation(s) for configurationitemwebhookexcludedresourceschild.
  name: Kaseya Configuration Item Webhook Excluded Resources Child API
  phrasing_intents:
  - id: ConfigurationItemWebhookExcludedResourcesChild_Query
    intent: List resources excluded from a configuration item webhook
    question: Which resources are excluded from a configuration item webhook?
  - id: ConfigurationItemWebhookExcludedResourcesChild_CreateEntity
    intent: Exclude a resource from a configuration item webhook
    question: How do I stop a configuration item webhook from firing for a particular resource?
  - id: ConfigurationItemWebhookExcludedResourcesChild_QueryItem
    intent: Get one excluded resource on a configuration item webhook
    question: Is a specific resource excluded from a configuration item webhook?
  - id: ConfigurationItemWebhookExcludedResourcesChild_DeleteEntity
    intent: Remove a resource exclusion from a webhook
    question: How do I stop a configuration item webhook from excluding a resource?
  - id: ConfigurationItemWebhookExcludedResourcesChild_QueryEntityInformation
    intent: Get excluded resources info for a CI webhook
    question: Which resources are excluded by a configuration item webhook?
  - id: ConfigurationItemWebhookExcludedResourcesChild_QueryFieldDefinitions
    intent: Get field definitions for excluded resources of a CI webhook
    question: What fields does the excluded-resources entity have for a CI webhook?
  - id: ConfigurationItemWebhookExcludedResourcesChild_QueryUserDefinedFieldDefinitions
    intent: List custom fields for webhook exclusions
    question: Which user-defined fields exist for the excluded resources of a configuration item webhook?
  phrasing_ops: 7
  slug: kaseya-configurationitemwebhookexcludedresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemWebhookFields API from Kaseya — 6 operation(s) for configurationitemwebhookfields.
  name: Kaseya Configuration Item Webhook Fields API
  phrasing_intents:
  - id: ConfigurationItemWebhookFields_UrlParameterQuery
    intent: Search webhook fields by URL parameter
    question: How do I search webhook fields using a query string parameter?
  - id: ConfigurationItemWebhookFields_Query
    intent: Query webhook fields with a POST body
    question: Can I filter webhook fields with a POST body request?
  - id: ConfigurationItemWebhookFields_QueryItem
    intent: Get one webhook field definition
    question: What are the details of a single webhook field?
  - id: ConfigurationItemWebhookFields_UrlParameterQueryCount
    intent: Count webhook fields by URL parameter
    question: How many webhook fields match a search term in the URL?
  - id: ConfigurationItemWebhookFields_QueryCount
    intent: Count configuration item webhook fields
    question: How many configuration item webhook fields match a filter?
  - id: ConfigurationItemWebhookFields_QueryEntityInformation
    intent: Get webhook field entity information
    question: What is the entity information for configuration item webhook fields in Autotask?
  - id: ConfigurationItemWebhookFields_QueryFieldDefinitions
    intent: List webhook field definitions
    question: What field names and types exist for configuration item webhook fields?
  - id: ConfigurationItemWebhookFields_QueryUserDefinedFieldDefinitions
    intent: List user-defined webhook field definitions
    question: Which user-defined fields exist on configuration item webhook fields?
  phrasing_ops: 8
  slug: kaseya-configurationitemwebhookfields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemWebhookFieldsChild API from Kaseya — 5 operation(s) for configurationitemwebhookfieldschild.
  name: Kaseya Configuration Item Webhook Fields Child API
  phrasing_intents:
  - id: ConfigurationItemWebhookFieldsChild_Query
    intent: List fields of a configuration item webhook
    question: Which fields are configured on a configuration item webhook?
  - id: ConfigurationItemWebhookFieldsChild_UpdateEntity
    intent: Replace a config item webhook field
    question: How do I overwrite one field on a configuration item webhook?
  - id: ConfigurationItemWebhookFieldsChild_CreateEntity
    intent: Add a field to a config item webhook
    question: How do I add a new field to a configuration item webhook?
  - id: ConfigurationItemWebhookFieldsChild_PatchEntity
    intent: Change a config item webhook field
    question: How do I change whether a config item webhook field is always displayed?
  - id: ConfigurationItemWebhookFieldsChild_QueryItem
    intent: Get one config item webhook field
    question: What are the settings of a specific field on a config item webhook?
  - id: ConfigurationItemWebhookFieldsChild_DeleteEntity
    intent: Remove a config item webhook field
    question: How do I remove a field from a configuration item webhook?
  - id: ConfigurationItemWebhookFieldsChild_QueryEntityInformation
    intent: Get config item webhook field metadata
    question: What metadata does the config item webhook fields collection have?
  - id: ConfigurationItemWebhookFieldsChild_QueryFieldDefinitions
    intent: List config item webhook field definitions
    question: Which fields can be configured on a configuration item webhook?
  phrasing_ops: 9
  slug: kaseya-configurationitemwebhookfieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemWebhooks API from Kaseya — 7 operation(s) for configurationitemwebhooks.
  name: Kaseya Configuration Item Webhooks API
  phrasing_intents:
  - id: ConfigurationItemWebhooks_UrlParameterQuery
    intent: Search configuration item webhooks by name
    question: How do I find configuration item webhooks by name using query parameters?
  - id: ConfigurationItemWebhooks_Query
    intent: Query configuration item webhooks with a filter
    question: Can I filter configuration item webhooks and include specific fields?
  - id: ConfigurationItemWebhooks_QueryItem
    intent: Get one configuration item webhook
    question: How do I look up a single configuration item webhook by ID?
  - id: ConfigurationItemWebhooks_DeleteEntity
    intent: Delete a configuration item webhook
    question: How do I remove a configuration item webhook?
  - id: ConfigurationItemWebhooks_UrlParameterQueryCount
    intent: Count configuration item webhooks by name
    question: How many configuration item webhooks match a name?
  - id: ConfigurationItemWebhooks_QueryCount
    intent: Count configuration item webhooks by JSON filter
    question: How many configuration item webhooks exist for a filter I send in the request body?
  - id: ConfigurationItemWebhooks_UpdateEntity
    intent: Update a configuration item webhook
    question: How do I change the URL or owner of a configuration item webhook?
  - id: ConfigurationItemWebhooks_CreateEntity
    intent: Create a configuration item webhook
    question: How do I create a webhook that notifies an email when configuration items change?
  phrasing_ops: 12
  slug: kaseya-configurationitemwebhooks-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemWebhookUdfFields API from Kaseya — 6 operation(s) for configurationitemwebhookudffields.
  name: Kaseya Configuration Item Webhook Udf Fields API
  phrasing_intents:
  - id: ConfigurationItemWebhookUdfFields_UrlParameterQuery
    intent: Search configuration item webhook UDF fields by name
    question: How do I find the configuration item webhook UDF fields that match a search term?
  - id: ConfigurationItemWebhookUdfFields_Query
    intent: Query configuration item webhook UDF fields
    question: What user defined fields can be sent in a configuration item webhook?
  - id: ConfigurationItemWebhookUdfFields_QueryItem
    intent: Get one configuration item webhook UDF field
    question: How do I fetch a single configuration item webhook UDF field by ID?
  - id: ConfigurationItemWebhookUdfFields_UrlParameterQueryCount
    intent: Count configuration item webhook UDF fields by name
    question: How many configuration item webhook UDF fields match a search term?
  - id: ConfigurationItemWebhookUdfFields_QueryCount
    intent: Count webhook UDF fields with a filter body
    question: How many configuration item webhook UDF fields match a filter I send in the request body?
  - id: ConfigurationItemWebhookUdfFields_QueryEntityInformation
    intent: Get configuration item webhook UDF entity info
    question: What type of entity do configuration item webhook UDF fields belong to?
  - id: ConfigurationItemWebhookUdfFields_QueryFieldDefinitions
    intent: List configuration item webhook UDF field definitions
    question: Which fields are defined on configuration item webhook UDF fields?
  - id: ConfigurationItemWebhookUdfFields_QueryUserDefinedFieldDefinitions
    intent: List user defined fields for webhook UDF entity
    question: Which user defined fields are used in configuration item webhook UDF fields?
  phrasing_ops: 8
  slug: kaseya-configurationitemwebhookudffields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ConfigurationItemWebhookUdfFieldsChild API from Kaseya — 5 operation(s) for configurationitemwebhookudffieldschild.
  name: Kaseya Configuration Item Webhook Udf Fields Child API
  phrasing_intents:
  - id: ConfigurationItemWebhookUdfFieldsChild_Query
    intent: List UDF fields on a configuration item webhook
    question: Which user-defined fields are subscribed to a configuration item webhook?
  - id: ConfigurationItemWebhookUdfFieldsChild_UpdateEntity
    intent: Replace a UDF field on a configuration item webhook
    question: How do I overwrite a user-defined field on a configuration item webhook?
  - id: ConfigurationItemWebhookUdfFieldsChild_CreateEntity
    intent: Add a UDF field to a configuration item webhook
    question: How do I subscribe a new user-defined field to a configuration item webhook?
  - id: ConfigurationItemWebhookUdfFieldsChild_PatchEntity
    intent: Update a UDF field on a configuration item webhook
    question: How do I change whether a user-defined field is displayed on a configuration item webhook?
  - id: ConfigurationItemWebhookUdfFieldsChild_QueryItem
    intent: Get one UDF field on a configuration item webhook
    question: What are the settings of a specific user-defined field on a configuration item webhook?
  - id: ConfigurationItemWebhookUdfFieldsChild_DeleteEntity
    intent: Remove a UDF field from a configuration item webhook
    question: How do I unsubscribe a user-defined field from a configuration item webhook?
  - id: ConfigurationItemWebhookUdfFieldsChild_QueryEntityInformation
    intent: Get UDF field metadata for a webhook
    question: What metadata does the UDF field collection on a configuration item webhook have?
  - id: ConfigurationItemWebhookUdfFieldsChild_QueryFieldDefinitions
    intent: List all UDF field definitions for a webhook
    question: Which field definitions exist for the user-defined fields on a configuration item webhook?
  phrasing_ops: 9
  slug: kaseya-configurationitemwebhookudffieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactBillingProductAssociations API from Kaseya — 6 operation(s) for contactbillingproductassociations.
  name: Kaseya Contact Billing Product Associations API
  phrasing_intents:
  - id: ContactBillingProductAssociations_UrlParameterQuery
    intent: Search contact billing product associations by URL
    question: How do I find which billing products are assigned to a contact?
  - id: ContactBillingProductAssociations_Query
    intent: Search contact billing product associations with a filter
    question: Can I filter contact billing product associations by a condition?
  - id: ContactBillingProductAssociations_QueryItem
    intent: Get one contact billing product association
    question: How do I look up a single contact billing product association?
  - id: ContactBillingProductAssociations_UrlParameterQueryCount
    intent: Count contact billing product associations by URL
    question: How many contact billing product associations match a search?
  - id: ContactBillingProductAssociations_QueryCount
    intent: Count contact billing product associations with a filter
    question: Can I count contact billing product associations that match a filter?
  - id: ContactBillingProductAssociations_QueryEntityInformation
    intent: Get contact billing product association metadata
    question: What fields exist on contact billing product associations?
  - id: ContactBillingProductAssociations_QueryFieldDefinitions
    intent: List fields on contact billing product associations
    question: Which fields can I query on contact billing product associations?
  - id: ContactBillingProductAssociations_QueryUserDefinedFieldDefinitions
    intent: List custom fields on contact billing product associations
    question: What user-defined fields are on contact billing product association records?
  phrasing_ops: 8
  slug: kaseya-contactbillingproductassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactBillingProductAssociationsChild API from Kaseya — 5 operation(s) for contactbillingproductassociationschild.
  name: Kaseya Contact Billing Product Associations Child API
  phrasing_intents:
  - id: ContactBillingProductAssociationsChild_Query
    intent: List billing product associations on a contact
    question: Which billing products are assigned to a contact?
  - id: ContactBillingProductAssociationsChild_UpdateEntity
    intent: Replace a contact's billing product association
    question: How do I replace a contact's product association with a new product?
  - id: ContactBillingProductAssociationsChild_CreateEntity
    intent: Add a billing product association to a contact
    question: How do I add a product to a contact's billing associations?
  - id: ContactBillingProductAssociationsChild_PatchEntity
    intent: Change a contact's billing product association
    question: Can I change just the expiration date of a contact's product association?
  - id: ContactBillingProductAssociationsChild_QueryItem
    intent: Get one billing product association on a contact
    question: What product and dates does a specific contact product association have?
  - id: ContactBillingProductAssociationsChild_DeleteEntity
    intent: Remove a billing product association from a contact
    question: How do I remove a product from a contact's billing associations?
  - id: ContactBillingProductAssociationsChild_QueryEntityInformation
    intent: Get the billing product association entity definition
    question: What fields does a contact's billing product association record have?
  - id: ContactBillingProductAssociationsChild_QueryFieldDefinitions
    intent: List fields of contact product associations
    question: Which fields make up a contact's billing product association?
  phrasing_ops: 9
  slug: kaseya-contactbillingproductassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactGroupContacts API from Kaseya — 6 operation(s) for contactgroupcontacts.
  name: Kaseya Contact Group Contacts API
  phrasing_intents:
  - id: ContactGroupContacts_UrlParameterQuery
    intent: Find contact group members by search
    question: How do I find the contacts in a contact group by searching their name?
  - id: ContactGroupContacts_Query
    intent: Query contact group members with a body filter
    question: Can I filter contact group members with a JSON body filter?
  - id: ContactGroupContacts_QueryItem
    intent: Get one contact group member
    question: How do I look up a single contact in a contact group by ID?
  - id: ContactGroupContacts_UrlParameterQueryCount
    intent: Count contact group members by search
    question: How many contacts are in a contact group matching a search?
  - id: ContactGroupContacts_QueryCount
    intent: Count contact group memberships
    question: How many contacts belong to each contact group?
  - id: ContactGroupContacts_QueryEntityInformation
    intent: Get contact group contact entity information
    question: What general entity information is available for contact group contacts in Autotask PSA?
  - id: ContactGroupContacts_QueryFieldDefinitions
    intent: List standard field definitions for group contacts
    question: Which standard fields are defined on contact group contact records?
  - id: ContactGroupContacts_QueryUserDefinedFieldDefinitions
    intent: List user-defined field definitions for group contacts
    question: Which custom fields have been added to contact group contact records?
  phrasing_ops: 8
  slug: kaseya-contactgroupcontacts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactGroupContactsChild API from Kaseya — 5 operation(s) for contactgroupcontactschild.
  name: Kaseya Contact Group Contacts Child API
  phrasing_intents:
  - id: ContactGroupContactsChild_Query
    intent: List contacts in a contact group
    question: Which contacts are in a particular contact group?
  - id: ContactGroupContactsChild_CreateEntity
    intent: Add a contact to a contact group
    question: How do I add a contact to a contact group?
  - id: ContactGroupContactsChild_QueryItem
    intent: Get a contact in a contact group
    question: Can I look up one contact inside a contact group?
  - id: ContactGroupContactsChild_DeleteEntity
    intent: Remove a contact from a contact group
    question: How do I take a contact out of a contact group?
  - id: ContactGroupContactsChild_QueryEntityInformation
    intent: Get contact group member entity info
    question: What entity information is available for contact group members?
  - id: ContactGroupContactsChild_QueryFieldDefinitions
    intent: List fields on contact group members
    question: Which fields can I read on a contact group member?
  - id: ContactGroupContactsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on contact group members
    question: Which user-defined fields exist on contact group members?
  phrasing_ops: 7
  slug: kaseya-contactgroupcontactschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Contacts API from Kaseya — 13 operation(s) for contacts.
  name: Kaseya Contacts API
  phrasing_intents:
  - id: Contacts_UrlParameterQuery
    intent: Search contacts with a GET query
    question: How do I find a contact by name with a simple GET search?
  - id: Contacts_Query
    intent: Search contacts with a POST body
    question: Can I send a complex contact search in a POST body?
  - id: Contacts_QueryItem
    intent: Get one contact
    question: How do I look up a single contact by ID?
  - id: Contacts_UrlParameterQueryCount
    intent: Count contacts with a GET query
    question: How many contacts match a search term?
  - id: Contacts_QueryCount
    intent: Count contacts with a POST body
    question: Can I count contacts using a POST body filter?
  - id: Contacts_QueryEntityInformation
    intent: Get contact entity information
    question: What entity information does the contacts API expose?
  - id: Contacts_QueryFieldDefinitions
    intent: List contact field definitions
    question: Which standard fields exist on contact records?
  - id: Contacts_QueryUserDefinedFieldDefinitions
    intent: List user-defined contact fields
    question: What custom fields have been added to contacts?
  phrasing_ops: 17
  slug: kaseya-contacts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactWebhookExcludedResources API from Kaseya — 6 operation(s) for contactwebhookexcludedresources.
  name: Kaseya Contact Webhook Excluded Resources API
  phrasing_intents:
  - id: ContactWebhookExcludedResources_UrlParameterQuery
    intent: Search excluded resources for contact webhooks
    question: Which contact webhook records are excluded from sync?
  - id: ContactWebhookExcludedResources_Query
    intent: Query contact webhook excluded resources
    question: How do I query the list of resources excluded from contact webhooks?
  - id: ContactWebhookExcludedResources_QueryItem
    intent: Get one contact webhook excluded resource
    question: What is the status of a single contact webhook excluded resource?
  - id: ContactWebhookExcludedResources_UrlParameterQueryCount
    intent: Count contact webhook excluded resources
    question: How many resources are excluded from contact webhooks?
  - id: ContactWebhookExcludedResources_QueryCount
    intent: Count contacts excluded from the contact webhook
    question: How many contacts are on the contact webhook exclusion list?
  - id: ContactWebhookExcludedResources_QueryEntityInformation
    intent: Get entity info for contact webhook exclusions
    question: What entity do the contact webhook exclusion records belong to?
  - id: ContactWebhookExcludedResources_QueryFieldDefinitions
    intent: List field definitions for the excluded contact entity
    question: Which fields make up the contact webhook excluded records?
  - id: ContactWebhookExcludedResources_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on the excluded contact entity
    question: What user-defined fields does the contact webhook excluded entity have?
  phrasing_ops: 8
  slug: kaseya-contactwebhookexcludedresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactWebhookExcludedResourcesChild API from Kaseya — 5 operation(s) for contactwebhookexcludedresourceschild.
  name: Kaseya Contact Webhook Excluded Resources Child API
  phrasing_intents:
  - id: ContactWebhookExcludedResourcesChild_Query
    intent: List resources excluded from a contact webhook
    question: Which resources are excluded from a contact's webhook?
  - id: ContactWebhookExcludedResourcesChild_CreateEntity
    intent: Exclude a resource from a contact webhook
    question: How do I stop a contact from receiving a webhook for a particular resource?
  - id: ContactWebhookExcludedResourcesChild_QueryItem
    intent: Get one excluded resource on a contact webhook
    question: What resource does a specific excluded resource ID refer to on a contact webhook?
  - id: ContactWebhookExcludedResourcesChild_DeleteEntity
    intent: Remove an excluded resource from a contact webhook
    question: How do I let a contact receive a webhook again for a resource?
  - id: ContactWebhookExcludedResourcesChild_QueryEntityInformation
    intent: Get metadata about the excluded resources collection
    question: What is the metadata for the excluded resources collection on a contact webhook?
  - id: ContactWebhookExcludedResourcesChild_QueryFieldDefinitions
    intent: List fields of the excluded resources collection
    question: Which fields can I query on the excluded resources collection?
  - id: ContactWebhookExcludedResourcesChild_QueryUserDefinedFieldDefinitions
    intent: List user defined fields excluded from a contact webhook
    question: Which user defined fields are excluded from a contact's webhooks?
  phrasing_ops: 7
  slug: kaseya-contactwebhookexcludedresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactWebhookFields API from Kaseya — 6 operation(s) for contactwebhookfields.
  name: Kaseya Contact Webhook Fields API
  slug: kaseya-contactwebhookfields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactWebhookFieldsChild API from Kaseya — 5 operation(s) for contactwebhookfieldschild.
  name: Kaseya Contact Webhook Fields Child API
  phrasing_intents:
  - id: ContactWebhookFieldsChild_Query
    intent: List fields of a contact webhook
    question: Which fields are included in a contact webhook?
  - id: ContactWebhookFieldsChild_UpdateEntity
    intent: Replace a contact webhook field
    question: How do I overwrite a field on a contact webhook?
  - id: ContactWebhookFieldsChild_CreateEntity
    intent: Add a field to a contact webhook
    question: How do I add a new field to a contact webhook?
  - id: ContactWebhookFieldsChild_PatchEntity
    intent: Update a contact webhook field
    question: Can I change whether a contact webhook field is always displayed?
  - id: ContactWebhookFieldsChild_QueryItem
    intent: Get one contact webhook field
    question: What are the settings of a specific contact webhook field?
  - id: ContactWebhookFieldsChild_DeleteEntity
    intent: Delete a contact webhook field
    question: How do I remove a field from a contact webhook?
  - id: ContactWebhookFieldsChild_QueryEntityInformation
    intent: Get contact webhook field metadata
    question: What metadata is available for contact webhook fields?
  - id: ContactWebhookFieldsChild_QueryFieldDefinitions
    intent: List contact webhook field definitions
    question: Which fields can be included in a contact webhook?
  phrasing_ops: 9
  slug: kaseya-contactwebhookfieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactWebhooks API from Kaseya — 7 operation(s) for contactwebhooks.
  name: Kaseya Contact Webhooks API
  phrasing_intents:
  - id: ContactWebhooks_UrlParameterQuery
    intent: Search contact webhooks by URL parameter
    question: Can I find contact webhooks by searching a URL parameter?
  - id: ContactWebhooks_Query
    intent: Query contact webhooks with a filter
    question: How do I filter contact webhooks with a POST query?
  - id: ContactWebhooks_QueryItem
    intent: Get one contact webhook
    question: Can I fetch a single contact webhook by ID?
  - id: ContactWebhooks_DeleteEntity
    intent: Delete a contact webhook
    question: How do I delete a contact webhook?
  - id: ContactWebhooks_UrlParameterQueryCount
    intent: Count contact webhooks by URL parameter
    question: How many contact webhooks match a URL parameter search?
  - id: ContactWebhooks_QueryCount
    intent: Count contact webhooks using a filter
    question: How many contact webhook records match a filter I define?
  - id: ContactWebhooks_UpdateEntity
    intent: Replace a contact webhook
    question: How do I fully replace a contact webhook's URL and settings?
  - id: ContactWebhooks_CreateEntity
    intent: Create a contact webhook
    question: How do I create a webhook that notifies an email when contact records change?
  phrasing_ops: 12
  slug: kaseya-contactwebhooks-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactWebhookUdfFields API from Kaseya — 6 operation(s) for contactwebhookudffields.
  name: Kaseya Contact Webhook Udf Fields API
  phrasing_intents:
  - id: ContactWebhookUdfFields_UrlParameterQuery
    intent: Find contact webhook UDF fields by search
    question: How do I find contact webhook user-defined fields matching a search?
  - id: ContactWebhookUdfFields_Query
    intent: Query contact webhook user-defined fields
    question: What user-defined fields does the contact webhook expose for filtering?
  - id: ContactWebhookUdfFields_QueryItem
    intent: Get one contact webhook UDF field
    question: How do I read a single contact webhook UDF field by ID?
  - id: ContactWebhookUdfFields_UrlParameterQueryCount
    intent: Count contact webhook UDF fields by search
    question: How many contact webhook UDF fields match a search?
  - id: ContactWebhookUdfFields_QueryCount
    intent: Count contact webhook UDF fields by filter
    question: How many contact webhook UDF fields does a filter condition return?
  - id: ContactWebhookUdfFields_QueryEntityInformation
    intent: Get contact webhook UDF entity information
    question: What entity information is available for contact webhook UDF fields?
  - id: ContactWebhookUdfFields_QueryFieldDefinitions
    intent: List field definitions for contact webhook UDF fields
    question: What standard fields are defined on the contact webhook UDF fields entity?
  - id: ContactWebhookUdfFields_QueryUserDefinedFieldDefinitions
    intent: List user-defined field definitions for contact webhooks
    question: Which custom user-defined fields are configured for contact webhooks?
  phrasing_ops: 8
  slug: kaseya-contactwebhookudffields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContactWebhookUdfFieldsChild API from Kaseya — 5 operation(s) for contactwebhookudffieldschild.
  name: Kaseya Contact Webhook Udf Fields Child API
  phrasing_intents:
  - id: ContactWebhookUdfFieldsChild_Query
    intent: List UDF fields on a contact webhook
    question: Which user-defined fields are set up on a contact webhook?
  - id: ContactWebhookUdfFieldsChild_UpdateEntity
    intent: Replace a contact webhook's UDF field settings
    question: How do I overwrite the user-defined field settings on a contact webhook?
  - id: ContactWebhookUdfFieldsChild_CreateEntity
    intent: Add a UDF field to a contact webhook
    question: How do I add a new user-defined field to a contact webhook?
  - id: ContactWebhookUdfFieldsChild_PatchEntity
    intent: Update a contact webhook's UDF field settings
    question: Can I change whether a contact webhook displays a UDF field?
  - id: ContactWebhookUdfFieldsChild_QueryItem
    intent: Get one UDF field on a contact webhook
    question: What does one user-defined field on a contact webhook contain?
  - id: ContactWebhookUdfFieldsChild_DeleteEntity
    intent: Remove a UDF field from a contact webhook
    question: How do I stop a contact webhook from receiving a user-defined field?
  - id: ContactWebhookUdfFieldsChild_QueryEntityInformation
    intent: Get UDF field metadata for a contact webhook
    question: What metadata does the UDF field collection on a contact webhook have?
  - id: ContactWebhookUdfFieldsChild_QueryFieldDefinitions
    intent: List all UDF field definitions for a contact webhook
    question: Which user-defined fields can be subscribed to on a contact webhook?
  phrasing_ops: 9
  slug: kaseya-contactwebhookudffieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractBillingRules API from Kaseya — 6 operation(s) for contractbillingrules.
  name: Kaseya Contract Billing Rules API
  phrasing_intents:
  - id: ContractBillingRules_UrlParameterQuery
    intent: Search contract billing rules by keyword
    question: How do I find contract billing rules that match a keyword?
  - id: ContractBillingRules_Query
    intent: Search contract billing rules with a filter
    question: Can I filter contract billing rules by a condition?
  - id: ContractBillingRules_QueryItem
    intent: Get one contract billing rule
    question: How do I read a single contract billing rule by ID?
  - id: ContractBillingRules_UrlParameterQueryCount
    intent: Count contract billing rules matching a keyword
    question: How many contract billing rules match a keyword?
  - id: ContractBillingRules_QueryCount
    intent: Count contract billing rules by filter
    question: How many contract billing rules does a filter expression match in my Datto|Autotask PSA?
  - id: ContractBillingRules_QueryEntityInformation
    intent: Get contract billing rules entity information
    question: What entity information does the contract billing rules object expose?
  - id: ContractBillingRules_QueryFieldDefinitions
    intent: List contract billing rules field definitions
    question: Which standard fields exist on the contract billing rules object?
  - id: ContractBillingRules_QueryUserDefinedFieldDefinitions
    intent: List user defined fields for billing rules
    question: What user defined fields are set up on contract billing rules?
  phrasing_ops: 8
  slug: kaseya-contractbillingrules-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractBillingRulesChild API from Kaseya — 5 operation(s) for contractbillingruleschild.
  name: Kaseya Contract Billing Rules Child API
  phrasing_intents:
  - id: ContractBillingRulesChild_Query
    intent: List billing rules on a contract
    question: What billing rules are set up on a contract?
  - id: ContractBillingRulesChild_UpdateEntity
    intent: Replace a contract billing rule
    question: How do I overwrite an existing billing rule on a contract?
  - id: ContractBillingRulesChild_CreateEntity
    intent: Add a billing rule to a contract
    question: How do I add a new billing rule to a contract?
  - id: ContractBillingRulesChild_PatchEntity
    intent: Change a contract billing rule
    question: How do I change just the daily proration price of a contract billing rule?
  - id: ContractBillingRulesChild_QueryItem
    intent: Get one contract billing rule
    question: What product and start date does one billing rule on a contract have?
  - id: ContractBillingRulesChild_DeleteEntity
    intent: Delete a contract billing rule
    question: How do I remove a billing rule from a contract?
  - id: ContractBillingRulesChild_QueryEntityInformation
    intent: Get billing rule field definitions
    question: What fields can I set on a contract billing rule?
  - id: ContractBillingRulesChild_QueryFieldDefinitions
    intent: Get billing rule field definitions
    question: What are the field definitions for the contract billing rule entity?
  phrasing_ops: 9
  slug: kaseya-contractbillingruleschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractBlockHourFactors API from Kaseya — 6 operation(s) for contractblockhourfactors.
  name: Kaseya Contract Block Hour Factors API
  phrasing_intents:
  - id: ContractBlockHourFactors_UrlParameterQuery
    intent: Search contract block hour factors by text
    question: How do I find block hour factors that match a keyword?
  - id: ContractBlockHourFactors_Query
    intent: Query contract block hour factors with a filter
    question: Can I filter contract block hour factors with a filter expression?
  - id: ContractBlockHourFactors_QueryItem
    intent: Get one contract block hour factor
    question: How do I look up a single block hour factor by ID?
  - id: ContractBlockHourFactors_UrlParameterQueryCount
    intent: Count contract block hour factors matching text
    question: How many contract block hour factors match a keyword?
  - id: ContractBlockHourFactors_QueryCount
    intent: Count block hour factors with a JSON filter
    question: How many contract block hour factors fit a JSON filter body in Autotask?
  - id: ContractBlockHourFactors_QueryEntityInformation
    intent: Get contract block hour factor entity metadata
    question: What does the entity information for contract block hour factors describe?
  - id: ContractBlockHourFactors_QueryFieldDefinitions
    intent: List standard fields of block hour factors
    question: What standard fields make up a contract block hour factor record?
  - id: ContractBlockHourFactors_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for block hour factors
    question: Which custom fields have been added to contract block hour factors?
  phrasing_ops: 8
  slug: kaseya-contractblockhourfactors-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractBlockHourFactorsChild API from Kaseya — 5 operation(s) for contractblockhourfactorschild.
  name: Kaseya Contract Block Hour Factors Child API
  phrasing_intents:
  - id: ContractBlockHourFactorsChild_Query
    intent: List block hour factors for a contract
    question: What hourly block factors are set on a contract?
  - id: ContractBlockHourFactorsChild_UpdateEntity
    intent: Replace block hour factors on a contract
    question: How do I overwrite the block hour factors on a contract?
  - id: ContractBlockHourFactorsChild_CreateEntity
    intent: Add block hour factors to a contract
    question: How do I add a block hour factor to a contract?
  - id: ContractBlockHourFactorsChild_PatchEntity
    intent: Change block hour factors on a contract
    question: Can I change just one block hour factor on a contract?
  - id: ContractBlockHourFactorsChild_QueryItem
    intent: Get one block hour factor on a contract
    question: What multiplier is set on a specific block hour factor of a contract?
  - id: ContractBlockHourFactorsChild_QueryEntityInformation
    intent: Get block hour factor entity info for a contract
    question: What does the block hour factor entity look like for a contract?
  - id: ContractBlockHourFactorsChild_QueryFieldDefinitions
    intent: List block hour factor fields for a contract
    question: Which fields make up a contract's block hour factor?
  - id: ContractBlockHourFactorsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined block hour factor fields for a contract
    question: Which user-defined fields exist on a contract's block hour factors?
  phrasing_ops: 8
  slug: kaseya-contractblockhourfactorschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractBlocks API from Kaseya — 6 operation(s) for contractblocks.
  name: Kaseya Contract Blocks API
  phrasing_intents:
  - id: ContractBlocks_UrlParameterQuery
    intent: Search contract blocks by name
    question: How do I find contract blocks by name using a GET search?
  - id: ContractBlocks_Query
    intent: Search contract blocks with a POST body
    question: Can I search contract blocks with a filter in a POST body?
  - id: ContractBlocks_QueryItem
    intent: Get a contract block
    question: How do I look up one contract block by ID?
  - id: ContractBlocks_UrlParameterQueryCount
    intent: Count contract blocks by name
    question: How many contract blocks match a name?
  - id: ContractBlocks_QueryCount
    intent: Count contract blocks matching a filter
    question: How many contract blocks match a particular filter in a POST count query?
  - id: ContractBlocks_QueryEntityInformation
    intent: Describe the contract block entity
    question: What does the entity information for contract blocks tell me?
  - id: ContractBlocks_QueryFieldDefinitions
    intent: List contract block field definitions
    question: Which standard fields make up a contract block?
  - id: ContractBlocks_QueryUserDefinedFieldDefinitions
    intent: List custom fields on contract blocks
    question: What user-defined custom fields exist on contract blocks?
  phrasing_ops: 8
  slug: kaseya-contractblocks-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractBlocksChild API from Kaseya — 5 operation(s) for contractblockschild.
  name: Kaseya Contract Blocks Child API
  phrasing_intents:
  - id: ContractBlocksChild_Query
    intent: List blocks on a contract
    question: What hours and rates are recorded on a contract's blocks?
  - id: ContractBlocksChild_UpdateEntity
    intent: Replace a contract block
    question: How do I overwrite a contract block's hours and rate?
  - id: ContractBlocksChild_CreateEntity
    intent: Add a block to a contract
    question: How do I add a new line item to a contract?
  - id: ContractBlocksChild_PatchEntity
    intent: Change a contract block
    question: How do I mark a contract block as paid?
  - id: ContractBlocksChild_QueryItem
    intent: Get one contract block
    question: What hours and rate are on a specific contract block?
  - id: ContractBlocksChild_QueryEntityInformation
    intent: Get contract block field definitions
    question: Which fields can I set on a contract block?
  - id: ContractBlocksChild_QueryFieldDefinitions
    intent: List contract block fields
    question: What fields exist on contract blocks?
  - id: ContractBlocksChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined contract block fields
    question: Which user-defined fields exist on contract blocks?
  phrasing_ops: 8
  slug: kaseya-contractblockschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractCharges API from Kaseya — 6 operation(s) for contractcharges.
  name: Kaseya Contract Charges API
  phrasing_intents:
  - id: ContractCharges_UrlParameterQuery
    intent: Search contract charges by URL
    question: How do I search contract charges with a simple URL parameter?
  - id: ContractCharges_Query
    intent: Search contract charges with a POST body
    question: Can I send a complex contract charges search in a POST body?
  - id: ContractCharges_QueryItem
    intent: Get a contract charge
    question: How do I look up one contract charge by ID?
  - id: ContractCharges_UrlParameterQueryCount
    intent: Count contract charges by URL
    question: How many contract charges match a search term?
  - id: ContractCharges_QueryCount
    intent: Count contract charges with a POST body filter
    question: How many contract charges are in Datto|Autotask for a given filter body?
  - id: ContractCharges_QueryEntityInformation
    intent: Get contract charges entity information
    question: What entity information does Autotask expose for contract charges?
  - id: ContractCharges_QueryFieldDefinitions
    intent: List contract charges field definitions
    question: What standard fields are available on contract charges?
  - id: ContractCharges_QueryUserDefinedFieldDefinitions
    intent: List contract charges user-defined fields
    question: Which custom fields exist on contract charges?
  phrasing_ops: 8
  slug: kaseya-contractcharges-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractChargesChild API from Kaseya — 5 operation(s) for contractchargeschild.
  name: Kaseya Contract Charges Child API
  phrasing_intents:
  - id: ContractChargesChild_Query
    intent: List charges on a contract
    question: What charges are on a particular contract?
  - id: ContractChargesChild_UpdateEntity
    intent: Replace a contract charge
    question: How do I overwrite a charge line on a contract?
  - id: ContractChargesChild_CreateEntity
    intent: Add a charge to a contract
    question: How do I add a new charge line to a contract?
  - id: ContractChargesChild_PatchEntity
    intent: Change a contract charge
    question: Can I change just the quantity or price of a contract charge?
  - id: ContractChargesChild_QueryItem
    intent: Get one contract charge
    question: What are the details of a specific charge on a contract?
  - id: ContractChargesChild_DeleteEntity
    intent: Delete a contract charge
    question: How do I remove a charge line from a contract?
  - id: ContractChargesChild_QueryEntityInformation
    intent: Get contract charge field info
    question: What fields can I set on a contract charge?
  - id: ContractChargesChild_QueryFieldDefinitions
    intent: List contract charge fields
    question: What are the standard fields on a contract charge?
  phrasing_ops: 9
  slug: kaseya-contractchargeschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionBillingCodes API from Kaseya — 6 operation(s) for contractexclusionbillingcodes.
  name: Kaseya Contract Exclusion Billing Codes API
  phrasing_intents:
  - id: ContractExclusionBillingCodes_UrlParameterQuery
    intent: Search contract exclusion billing codes by text
    question: Which contract billing codes are excluded from a given text search?
  - id: ContractExclusionBillingCodes_Query
    intent: Search contract exclusion billing codes with a POST body
    question: How do I filter contract exclusion billing codes with a filter expression?
  - id: ContractExclusionBillingCodes_QueryItem
    intent: Get one contract exclusion billing code
    question: What is the name and code of a single contract exclusion billing code?
  - id: ContractExclusionBillingCodes_UrlParameterQueryCount
    intent: Count contract exclusion billing codes by text
    question: How many contract exclusion billing codes match a given text?
  - id: ContractExclusionBillingCodes_QueryCount
    intent: Count excluded billing codes by filter body
    question: How many contract exclusion billing codes match a JSON filter in a POST query?
  - id: ContractExclusionBillingCodes_QueryEntityInformation
    intent: Get contract exclusion billing codes entity info
    question: What entity information does the contract exclusion billing codes resource expose?
  - id: ContractExclusionBillingCodes_QueryFieldDefinitions
    intent: List fields of contract exclusion billing codes
    question: Which fields are available on contract exclusion billing codes?
  - id: ContractExclusionBillingCodes_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on exclusion billing codes
    question: What user-defined fields exist on contract exclusion billing codes?
  phrasing_ops: 8
  slug: kaseya-contractexclusionbillingcodes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionBillingCodesChild API from Kaseya — 5 operation(s) for contractexclusionbillingcodeschild.
  name: Kaseya Contract Exclusion Billing Codes Child API
  phrasing_intents:
  - id: ContractExclusionBillingCodesChild_Query
    intent: List billing codes excluded from a contract
    question: Which billing codes are excluded from a contract?
  - id: ContractExclusionBillingCodesChild_CreateEntity
    intent: Add a billing code to a contract's exclusion list
    question: How do I exclude a billing code from a contract?
  - id: ContractExclusionBillingCodesChild_QueryItem
    intent: Get one excluded billing code on a contract
    question: What billing code is excluded at a given ID on a contract?
  - id: ContractExclusionBillingCodesChild_DeleteEntity
    intent: Remove a billing code from a contract's exclusion list
    question: How do I stop excluding a billing code from a contract?
  - id: ContractExclusionBillingCodesChild_QueryEntityInformation
    intent: Get exclusion billing code entity info for a contract
    question: What fields does the exclusion billing code table have?
  - id: ContractExclusionBillingCodesChild_QueryFieldDefinitions
    intent: List fields of the contract exclusion billing codes entity
    question: Which fields make up the contract exclusion billing codes entity?
  - id: ContractExclusionBillingCodesChild_QueryUserDefinedFieldDefinitions
    intent: Get user-defined field definitions for exclusion codes
    question: Which custom fields exist on exclusion billing codes?
  phrasing_ops: 7
  slug: kaseya-contractexclusionbillingcodeschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionRoles API from Kaseya — 6 operation(s) for contractexclusionroles.
  name: Kaseya Contract Exclusion Roles API
  phrasing_intents:
  - id: ContractExclusionRoles_UrlParameterQuery
    intent: Find contract exclusion roles by search term
    question: Which contract exclusion roles match a given search term?
  - id: ContractExclusionRoles_Query
    intent: Query contract exclusion roles with a POST body
    question: Can I filter contract exclusion roles with a full POST body query?
  - id: ContractExclusionRoles_QueryItem
    intent: Get one contract exclusion role
    question: What are the details of a single contract exclusion role?
  - id: ContractExclusionRoles_UrlParameterQueryCount
    intent: Count contract exclusion roles matching a search
    question: How many contract exclusion roles match a search term?
  - id: ContractExclusionRoles_QueryCount
    intent: Count contract exclusion roles by filter
    question: What's the total number of contract exclusion roles that satisfy a filter in Autotask PSA?
  - id: ContractExclusionRoles_QueryEntityInformation
    intent: Get contract exclusion roles entity information
    question: What does Autotask say about the contract exclusion roles entity itself?
  - id: ContractExclusionRoles_QueryFieldDefinitions
    intent: List contract exclusion role field definitions
    question: What standard fields make up a contract exclusion role record?
  - id: ContractExclusionRoles_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for exclusion roles
    question: Which user-defined fields have been configured on contract exclusion roles?
  phrasing_ops: 8
  slug: kaseya-contractexclusionroles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionRolesChild API from Kaseya — 5 operation(s) for contractexclusionroleschild.
  name: Kaseya Contract Exclusion Roles Child API
  phrasing_intents:
  - id: ContractExclusionRolesChild_Query
    intent: List roles excluded from a contract
    question: Which roles are excluded from a contract?
  - id: ContractExclusionRolesChild_CreateEntity
    intent: Add an excluded role to a contract
    question: How do I exclude a role from a contract?
  - id: ContractExclusionRolesChild_QueryItem
    intent: Get one excluded role on a contract
    question: What role is excluded by a given exclusion role ID?
  - id: ContractExclusionRolesChild_DeleteEntity
    intent: Remove an excluded role from a contract
    question: How do I lift a role exclusion from a contract?
  - id: ContractExclusionRolesChild_QueryEntityInformation
    intent: Get metadata about the contract exclusion roles entity
    question: What is the entity information for contract exclusion roles?
  - id: ContractExclusionRolesChild_QueryFieldDefinitions
    intent: List fields of the contract exclusion roles entity
    question: Which fields make up a contract exclusion role?
  - id: ContractExclusionRolesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of contract exclusion roles
    question: What user-defined fields exist on contract exclusion roles?
  phrasing_ops: 7
  slug: kaseya-contractexclusionroleschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionSetExcludedRoles API from Kaseya — 6 operation(s) for contractexclusionsetexcludedroles.
  name: Kaseya Contract Exclusion Set Excluded Roles API
  phrasing_intents:
  - id: ContractExclusionSetExcludedRoles_UrlParameterQuery
    intent: Search excluded roles in a contract exclusion set
    question: Which roles are excluded from a contract exclusion set?
  - id: ContractExclusionSetExcludedRoles_Query
    intent: Query contract exclusion set excluded roles
    question: How do I query excluded roles on a contract exclusion set?
  - id: ContractExclusionSetExcludedRoles_QueryItem
    intent: Get one contract exclusion set excluded role
    question: What roles are excluded in a specific contract exclusion set?
  - id: ContractExclusionSetExcludedRoles_UrlParameterQueryCount
    intent: Count contract exclusion set excluded roles
    question: How many roles are excluded from a contract exclusion set?
  - id: ContractExclusionSetExcludedRoles_QueryCount
    intent: Count contract exclusion roles
    question: How many contract exclusion roles exist?
  - id: ContractExclusionSetExcludedRoles_QueryEntityInformation
    intent: Get excluded roles entity information
    question: What does the entity information for contract exclusion set excluded roles tell me?
  - id: ContractExclusionSetExcludedRoles_QueryFieldDefinitions
    intent: List excluded roles field definitions
    question: What standard fields are defined on the contract exclusion set excluded roles entity?
  - id: ContractExclusionSetExcludedRoles_QueryUserDefinedFieldDefinitions
    intent: List excluded roles user-defined field definitions
    question: Which custom user-defined fields exist on contract exclusion set excluded roles?
  phrasing_ops: 8
  slug: kaseya-contractexclusionsetexcludedroles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionSetExcludedRolesChild API from Kaseya — 5 operation(s) for contractexclusionsetexcludedroleschild.
  name: Kaseya Contract Exclusion Set Excluded Roles Child API
  phrasing_intents:
  - id: ContractExclusionSetExcludedRolesChild_Query
    intent: List roles excluded from a contract exclusion set
    question: Which user roles are excluded from a contract exclusion set?
  - id: ContractExclusionSetExcludedRolesChild_CreateEntity
    intent: Add a role to a contract exclusion set
    question: How do I exclude a user role from a contract exclusion set?
  - id: ContractExclusionSetExcludedRolesChild_QueryItem
    intent: Get one excluded role in a contract exclusion set
    question: What role is excluded at a given ID in a contract exclusion set?
  - id: ContractExclusionSetExcludedRolesChild_DeleteEntity
    intent: Remove a role from a contract exclusion set
    question: How do I stop excluding a role from a contract exclusion set?
  - id: ContractExclusionSetExcludedRolesChild_QueryEntityInformation
    intent: Get excluded roles entity information
    question: What record types and fields can a contract exclusion set's excluded roles children be queried for?
  - id: ContractExclusionSetExcludedRolesChild_QueryFieldDefinitions
    intent: List fields of excluded roles in a contract exclusion set
    question: Which fields exist on the excluded roles table of a contract exclusion set?
  - id: ContractExclusionSetExcludedRolesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of excluded roles
    question: What user-defined fields are on the excluded roles table?
  phrasing_ops: 7
  slug: kaseya-contractexclusionsetexcludedroleschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionSetExcludedWorkTypes API from Kaseya — 6 operation(s) for contractexclusionsetexcludedworktypes.
  name: Kaseya Contract Exclusion Set Excluded Work Types API
  phrasing_intents:
  - id: ContractExclusionSetExcludedWorkTypes_UrlParameterQuery
    intent: Search excluded work types by name
    question: Which work types are excluded from a contract exclusion set?
  - id: ContractExclusionSetExcludedWorkTypes_Query
    intent: Query excluded work types with a body filter
    question: Can I filter excluded work types with a request body filter?
  - id: ContractExclusionSetExcludedWorkTypes_QueryItem
    intent: Get one excluded work type
    question: What work type is excluded in a given exclusion set?
  - id: ContractExclusionSetExcludedWorkTypes_UrlParameterQueryCount
    intent: Count excluded work types by name
    question: How many work types are excluded from a contract exclusion set?
  - id: ContractExclusionSetExcludedWorkTypes_QueryCount
    intent: Count work types excluded from contract sets
    question: How many work types are excluded from contract exclusion sets?
  - id: ContractExclusionSetExcludedWorkTypes_QueryEntityInformation
    intent: Get entity information for excluded work types
    question: What entity information does Autotask expose for contract exclusion set excluded work types?
  - id: ContractExclusionSetExcludedWorkTypes_QueryFieldDefinitions
    intent: List fields for contract-excluded work types
    question: Which fields are defined for work types excluded from contract sets?
  - id: ContractExclusionSetExcludedWorkTypes_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for contract-excluded work types
    question: What custom fields exist on work types excluded from contract sets?
  phrasing_ops: 8
  slug: kaseya-contractexclusionsetexcludedworktypes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionSetExcludedWorkTypesChild API from Kaseya — 5 operation(s) for contractexclusionsetexcludedworktypeschild.
  name: Kaseya Contract Exclusion Set Excluded Work Types Child API
  phrasing_intents:
  - id: ContractExclusionSetExcludedWorkTypesChild_Query
    intent: List work types excluded from a contract exclusion set
    question: Which work types are excluded from a contract exclusion set?
  - id: ContractExclusionSetExcludedWorkTypesChild_CreateEntity
    intent: Add a work type to a contract exclusion set
    question: How do I exclude a work type from a contract exclusion set?
  - id: ContractExclusionSetExcludedWorkTypesChild_QueryItem
    intent: Get one excluded work type on a contract exclusion set
    question: What work type is excluded at a given ID on a contract exclusion set?
  - id: ContractExclusionSetExcludedWorkTypesChild_DeleteEntity
    intent: Remove a work type from a contract exclusion set
    question: How do I stop excluding a work type from a contract exclusion set?
  - id: ContractExclusionSetExcludedWorkTypesChild_QueryEntityInformation
    intent: Get excluded work types entity info for a set
    question: What entity type and fields are used for work types excluded from a contract set?
  - id: ContractExclusionSetExcludedWorkTypesChild_QueryFieldDefinitions
    intent: Get excluded work types field definitions for a set
    question: Which fields make up the excluded work types record in a contract exclusion set?
  - id: ContractExclusionSetExcludedWorkTypesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of excluded work types
    question: What user-defined fields exist on excluded work types?
  phrasing_ops: 7
  slug: kaseya-contractexclusionsetexcludedworktypeschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractExclusionSets API from Kaseya — 7 operation(s) for contractexclusionsets.
  name: Kaseya Contract Exclusion Sets API
  phrasing_intents:
  - id: ContractExclusionSets_UrlParameterQuery
    intent: Search contract exclusion sets by name
    question: How do I find contract exclusion sets whose name matches a keyword?
  - id: ContractExclusionSets_Query
    intent: Search contract exclusion sets with a POST body
    question: Can I filter contract exclusion sets with a POST body filter?
  - id: ContractExclusionSets_QueryItem
    intent: Get one contract exclusion set
    question: How do I look up a single contract exclusion set by ID?
  - id: ContractExclusionSets_DeleteEntity
    intent: Delete a contract exclusion set
    question: How do I remove a contract exclusion set?
  - id: ContractExclusionSets_UrlParameterQueryCount
    intent: Count contract exclusion sets by name
    question: How many contract exclusion sets match a keyword?
  - id: ContractExclusionSets_QueryCount
    intent: Count contract exclusion sets by POST filter
    question: How many contract exclusion sets pass a filter I send in the request body?
  - id: ContractExclusionSets_UpdateEntity
    intent: Replace a contract exclusion set
    question: How do I rename or deactivate an existing contract exclusion set?
  - id: ContractExclusionSets_CreateEntity
    intent: Create a contract exclusion set
    question: How do I add a new contract exclusion set?
  phrasing_ops: 12
  slug: kaseya-contractexclusionsets-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractMilestones API from Kaseya — 6 operation(s) for contractmilestones.
  name: Kaseya Contract Milestones API
  phrasing_intents:
  - id: ContractMilestones_UrlParameterQuery
    intent: Search contract milestones by URL parameters
    question: How do I search contract milestones with a URL parameter query?
  - id: ContractMilestones_Query
    intent: Search contract milestones with a POST body
    question: Can I search contract milestones with a filter sent in the request body?
  - id: ContractMilestones_QueryItem
    intent: Get a contract milestone
    question: How do I look up one contract milestone by ID?
  - id: ContractMilestones_UrlParameterQueryCount
    intent: Count contract milestones by URL parameters
    question: How many contract milestones match a search term?
  - id: ContractMilestones_QueryCount
    intent: Count contract milestones with a POST body
    question: Can I count contract milestones with a filter in the request body?
  - id: ContractMilestones_QueryEntityInformation
    intent: Get contract milestone entity information
    question: What fields and records does the contract milestones module support?
  - id: ContractMilestones_QueryFieldDefinitions
    intent: Get field definitions for contract milestones
    question: Which fields make up a contract milestone record?
  - id: ContractMilestones_QueryUserDefinedFieldDefinitions
    intent: Get user-defined field definitions for contract milestones
    question: Which user-defined fields exist on contract milestone records?
  phrasing_ops: 8
  slug: kaseya-contractmilestones-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractMilestonesChild API from Kaseya — 5 operation(s) for contractmilestoneschild.
  name: Kaseya Contract Milestones Child API
  phrasing_intents:
  - id: ContractMilestonesChild_Query
    intent: List a contract's milestone payments
    question: What milestone payments are set up on a contract?
  - id: ContractMilestonesChild_UpdateEntity
    intent: Replace a contract milestone payment
    question: How do I change the amount or due date of a contract milestone?
  - id: ContractMilestonesChild_CreateEntity
    intent: Add a milestone payment to a contract
    question: How do I add a new milestone payment to a contract?
  - id: ContractMilestonesChild_PatchEntity
    intent: Change a contract milestone payment
    question: Can I change just the due date of a contract milestone without resending it?
  - id: ContractMilestonesChild_QueryItem
    intent: Get one contract milestone payment
    question: What amount and due date does one contract milestone have?
  - id: ContractMilestonesChild_QueryEntityInformation
    intent: Get contract milestone metadata
    question: What fields does a contract milestone record have?
  - id: ContractMilestonesChild_QueryFieldDefinitions
    intent: List contract milestone fields
    question: Which fields are defined on contract milestone payments?
  - id: ContractMilestonesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on contract milestones
    question: What user-defined fields exist on contract milestone payments?
  phrasing_ops: 8
  slug: kaseya-contractmilestoneschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractNoteAttachments API from Kaseya — 5 operation(s) for contractnoteattachments.
  name: Kaseya Contract Note Attachments API
  phrasing_intents:
  - id: ContractNoteAttachments_QueryEntityInformation
    intent: Get the contract note attachment entity
    question: What fields and relationships does the contract note attachment entity have?
  - id: ContractNoteAttachments_QueryFieldDefinitions
    intent: Get field definitions for note attachments
    question: What field definitions are available for contract note attachments?
  - id: ContractNoteAttachments_UrlParameterQuery
    intent: Search contract note attachments by text
    question: How do I find contract note attachments that mention a keyword?
  - id: ContractNoteAttachments_Query
    intent: Query contract note attachments with a body filter
    question: Can I filter contract note attachments with a JSON body filter?
  - id: ContractNoteAttachments_QueryItem
    intent: Get a contract note attachment
    question: How do I fetch one contract note attachment by ID?
  - id: ContractNoteAttachments_UrlParameterQueryCount
    intent: Count note attachments matching text
    question: How many contract note attachments match a keyword?
  - id: ContractNoteAttachments_QueryCount
    intent: Count contract note attachments by JSON filter
    question: How many contract note attachments match a JSON filter body?
  phrasing_ops: 7
  slug: kaseya-contractnoteattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractNoteAttachmentsChild API from Kaseya — 2 operation(s) for contractnoteattachmentschild.
  name: Kaseya Contract Note Attachments Child API
  phrasing_intents:
  - id: ContractNoteAttachmentsChild_Query
    intent: List attachments on a contract note
    question: What files are attached to a contract note?
  - id: ContractNoteAttachmentsChild_CreateEntity
    intent: Attach a file to a contract note
    question: How do I attach a file to a contract note?
  - id: ContractNoteAttachmentsChild_QueryItem
    intent: Get one contract note attachment
    question: How do I download a single file attached to a contract note?
  - id: ContractNoteAttachmentsChild_DeleteEntity
    intent: Remove an attachment from a contract note
    question: How do I remove a file from a contract note?
  phrasing_ops: 4
  slug: kaseya-contractnoteattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractNotes API from Kaseya — 6 operation(s) for contractnotes.
  name: Kaseya Contract Notes API
  phrasing_intents:
  - id: ContractNotes_UrlParameterQuery
    intent: Search contract notes with a URL query
    question: How do I search contract notes by a keyword in the URL query?
  - id: ContractNotes_Query
    intent: Search contract notes with a POST body
    question: Can I search contract notes with a filter in a POST body?
  - id: ContractNotes_QueryItem
    intent: Get one contract note
    question: How do I read a single contract note by ID?
  - id: ContractNotes_UrlParameterQueryCount
    intent: Count contract notes matching a URL query
    question: How many contract notes match a keyword in the URL query?
  - id: ContractNotes_QueryCount
    intent: Count contract notes using a filter body
    question: How many contract notes match a filter I send in the request body?
  - id: ContractNotes_QueryEntityInformation
    intent: Get contract notes entity information
    question: What does the entity information for contract notes tell me?
  - id: ContractNotes_QueryFieldDefinitions
    intent: List contract note field definitions
    question: Which standard fields make up a contract note?
  - id: ContractNotes_QueryUserDefinedFieldDefinitions
    intent: List contract note user-defined fields
    question: What custom fields have been defined on contract notes?
  phrasing_ops: 8
  slug: kaseya-contractnotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractNotesChild API from Kaseya — 5 operation(s) for contractnoteschild.
  name: Kaseya Contract Notes Child API
  phrasing_intents:
  - id: ContractNotesChild_Query
    intent: List notes on a contract
    question: What notes have been added to a contract?
  - id: ContractNotesChild_UpdateEntity
    intent: Replace a contract note
    question: How do I overwrite a note on a contract?
  - id: ContractNotesChild_CreateEntity
    intent: Add a note to a contract
    question: How do I add a note to a contract?
  - id: ContractNotesChild_PatchEntity
    intent: Change a contract note
    question: How do I change just the description of a contract note?
  - id: ContractNotesChild_QueryItem
    intent: Get one contract note
    question: What does a specific note on a contract say?
  - id: ContractNotesChild_QueryEntityInformation
    intent: Get contract notes metadata
    question: What metadata does the contract notes entity have?
  - id: ContractNotesChild_QueryFieldDefinitions
    intent: List contract notes fields
    question: Which fields can a contract note have?
  - id: ContractNotesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on contract notes
    question: Which user-defined fields are on contract notes?
  phrasing_ops: 8
  slug: kaseya-contractnoteschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractRates API from Kaseya — 6 operation(s) for contractrates.
  name: Kaseya Contract Rates API
  phrasing_intents:
  - id: ContractRates_UrlParameterQuery
    intent: Search contract rates by text
    question: How do I search contract rates by a keyword?
  - id: ContractRates_Query
    intent: Search contract rates with a POST body
    question: Can I filter contract rates with a POST body search?
  - id: ContractRates_QueryItem
    intent: Get a contract rate
    question: How do I look up one contract rate by ID?
  - id: ContractRates_UrlParameterQueryCount
    intent: Count contract rates matching text
    question: How many contract rates match a keyword?
  - id: ContractRates_QueryCount
    intent: Count contract rates matching a filter
    question: How many contract rates match my filter?
  - id: ContractRates_QueryEntityInformation
    intent: Get the contract rates entity definition
    question: What does the contract rates entity look like in Autotask?
  - id: ContractRates_QueryFieldDefinitions
    intent: List contract rates field definitions
    question: Which fields exist on contract rates?
  - id: ContractRates_QueryUserDefinedFieldDefinitions
    intent: List contract rates custom fields
    question: What custom fields are defined on contract rates?
  phrasing_ops: 8
  slug: kaseya-contractrates-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractRatesChild API from Kaseya — 5 operation(s) for contractrateschild.
  name: Kaseya Contract Rates Child API
  phrasing_intents:
  - id: ContractRatesChild_Query
    intent: List hourly rates on a contract
    question: What hourly rates are set on a contract?
  - id: ContractRatesChild_UpdateEntity
    intent: Update hourly rates for a contract
    question: How do I change the hourly rate on an existing contract?
  - id: ContractRatesChild_CreateEntity
    intent: Add an hourly rate to a contract
    question: How do I add an hourly rate line to a contract?
  - id: ContractRatesChild_PatchEntity
    intent: Patch hourly rates on a contract
    question: Can I partially update a contract's hourly rates?
  - id: ContractRatesChild_QueryItem
    intent: Get one hourly rate on a contract
    question: What hourly rate is set for a specific role on a contract?
  - id: ContractRatesChild_QueryEntityInformation
    intent: Get contract rates metadata
    question: What metadata does the contract rates entity have?
  - id: ContractRatesChild_QueryFieldDefinitions
    intent: List fields on contract rates
    question: Which fields make up a contract rate?
  - id: ContractRatesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on contract rates
    question: Which user-defined fields exist on contract rates?
  phrasing_ops: 8
  slug: kaseya-contractrateschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractRetainers API from Kaseya — 6 operation(s) for contractretainers.
  name: Kaseya Contract Retainers API
  phrasing_intents:
  - id: ContractRetainers_UrlParameterQuery
    intent: Search contract retainers by text
    question: How do I find contract retainers that mention a word?
  - id: ContractRetainers_Query
    intent: Search contract retainers with a POST body
    question: Can I filter contract retainers with a JSON body?
  - id: ContractRetainers_QueryItem
    intent: Get one contract retainer
    question: What do I know about a single contract retainer by id?
  - id: ContractRetainers_UrlParameterQueryCount
    intent: Count contract retainers by text
    question: How many contract retainers match a search term?
  - id: ContractRetainers_QueryCount
    intent: Count contract retainers
    question: How many contract retainers are in my account?
  - id: ContractRetainers_QueryEntityInformation
    intent: Get contract retainer entity info
    question: What is the entity name and display label for contract retainers?
  - id: ContractRetainers_QueryFieldDefinitions
    intent: Get field definitions for contract retainers
    question: Which fields can I query on contract retainers?
  - id: ContractRetainers_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions for contract retainers
    question: What custom fields have been added to contract retainers in Autotask?
  phrasing_ops: 8
  slug: kaseya-contractretainers-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractRetainersChild API from Kaseya — 5 operation(s) for contractretainerschild.
  name: Kaseya Contract Retainers Child API
  phrasing_intents:
  - id: ContractRetainersChild_Query
    intent: List a contract's retainers
    question: What retainers are on a managed service contract?
  - id: ContractRetainersChild_UpdateEntity
    intent: Replace a contract retainer
    question: How do I fully replace a retainer line on a contract?
  - id: ContractRetainersChild_CreateEntity
    intent: Add a retainer to a contract
    question: How do I add a retainer line to a managed service contract?
  - id: ContractRetainersChild_PatchEntity
    intent: Change a contract retainer
    question: How do I change just the amount of a retainer on a contract?
  - id: ContractRetainersChild_QueryItem
    intent: Get one contract retainer
    question: What amount and status does a specific retainer line have?
  - id: ContractRetainersChild_QueryEntityInformation
    intent: Get contract retainer entity info
    question: What fields does a contract retainer have?
  - id: ContractRetainersChild_QueryFieldDefinitions
    intent: List retainer fields
    question: Which fields can I set on a contract retainer?
  - id: ContractRetainersChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined retainer fields
    question: Which user-defined fields exist on contract retainers?
  phrasing_ops: 8
  slug: kaseya-contractretainerschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractRoleCosts API from Kaseya — 6 operation(s) for contractrolecosts.
  name: Kaseya Contract Role Costs API
  phrasing_intents:
  - id: ContractRoleCosts_UrlParameterQuery
    intent: Search contract role costs by text
    question: How do I find contract role costs that match a keyword?
  - id: ContractRoleCosts_Query
    intent: Search contract role costs with a POST body
    question: Can I filter contract role costs with a POST body and a filter expression?
  - id: ContractRoleCosts_QueryItem
    intent: Get one contract role cost
    question: How do I look up a single contract role cost by ID?
  - id: ContractRoleCosts_UrlParameterQueryCount
    intent: Count contract role costs matching text
    question: How many contract role costs match a keyword?
  - id: ContractRoleCosts_QueryCount
    intent: Count contract role costs rows
    question: How many contract role cost records match my filter?
  - id: ContractRoleCosts_QueryEntityInformation
    intent: Get contract role costs entity information
    question: What general metadata does the contract role costs entity expose?
  - id: ContractRoleCosts_QueryFieldDefinitions
    intent: List fields of the contract role costs entity
    question: Which standard fields are available on contract role costs?
  - id: ContractRoleCosts_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on contract role costs
    question: Which user-defined fields exist on contract role costs?
  phrasing_ops: 8
  slug: kaseya-contractrolecosts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractRoleCostsChild API from Kaseya — 5 operation(s) for contractrolecostschild.
  name: Kaseya Contract Role Costs Child API
  phrasing_intents:
  - id: ContractRoleCostsChild_Query
    intent: List role costs on a contract
    question: What hourly rates are set for roles on a contract?
  - id: ContractRoleCostsChild_UpdateEntity
    intent: Replace a role cost entry
    question: How do I overwrite a role cost entry on a contract?
  - id: ContractRoleCostsChild_CreateEntity
    intent: Add a role cost entry
    question: How do I add a new hourly rate for a role on a contract?
  - id: ContractRoleCostsChild_PatchEntity
    intent: Change a role cost entry
    question: Can I change just the rate on an existing role cost entry?
  - id: ContractRoleCostsChild_QueryItem
    intent: Get one role cost entry
    question: What rate is set for a specific role cost entry?
  - id: ContractRoleCostsChild_QueryEntityInformation
    intent: Get role cost entity info
    question: What does the role cost entity look like on a contract?
  - id: ContractRoleCostsChild_QueryFieldDefinitions
    intent: List role cost fields
    question: Which fields make up a role cost entry?
  - id: ContractRoleCostsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined role cost fields
    question: What custom fields exist on role cost entries?
  phrasing_ops: 8
  slug: kaseya-contractrolecostschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Contracts API from Kaseya — 14 operation(s) for contracts.
  name: Kaseya Contracts API
  phrasing_intents:
  - id: Contracts_UrlParameterQuery
    intent: Search contracts with a GET query
    question: How do I find contracts matching a search term with a GET request?
  - id: Contracts_Query
    intent: Search contracts with a POST body
    question: Can I send a complex contract search in a POST body?
  - id: Contracts_QueryItem
    intent: Get one contract
    question: How do I look up a single contract by ID?
  - id: Contracts_UrlParameterQueryCount
    intent: Count contracts with a GET query
    question: How many contracts match my search term?
  - id: Contracts_QueryCount
    intent: Count contracts with a POST body
    question: Can I count contracts with a POST body instead of a GET query?
  - id: Contracts_UpdateEntity
    intent: Replace a contract
    question: How do I overwrite a contract's fields in one call?
  - id: Contracts_CreateEntity
    intent: Create a contract
    question: How do I create a new contract?
  - id: Contracts_PatchEntity
    intent: Patch a contract
    question: Can I change just one field on a contract?
  phrasing_ops: 18
  slug: kaseya-contracts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceAdjustments API from Kaseya — 4 operation(s) for contractserviceadjustments.
  name: Kaseya Contract Service Adjustments API
  phrasing_intents:
  - id: ContractServiceAdjustments_CreateEntity
    intent: Adjust a contract service's unit price or cost
    question: How do I change the unit price of a service on a contract?
  - id: ContractServiceAdjustments_QueryEntityInformation
    intent: Get contract service adjustment entity info
    question: What general entity information does Autotask expose for contract service adjustments?
  - id: ContractServiceAdjustments_QueryFieldDefinitions
    intent: List standard fields on service adjustments
    question: What standard field names and data types exist on contract service adjustment records?
  - id: ContractServiceAdjustments_QueryUserDefinedFieldDefinitions
    intent: List custom fields on service adjustments
    question: Which user-defined fields can I set on contract service adjustments?
  phrasing_ops: 4
  slug: kaseya-contractserviceadjustments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceAdjustmentsChild API from Kaseya — 4 operation(s) for contractserviceadjustmentschild.
  name: Kaseya Contract Service Adjustments Child API
  phrasing_intents:
  - id: ContractServiceAdjustmentsChild_CreateEntity
    intent: Adjust a service line on a contract
    question: How do I change the unit cost or price of a service line on a contract?
  - id: ContractServiceAdjustmentsChild_QueryEntityInformation
    intent: Get service adjustment fields for a contract
    question: What fields can I set on a service adjustment for a contract?
  - id: ContractServiceAdjustmentsChild_QueryFieldDefinitions
    intent: List service adjustment fields for a contract
    question: Which fields are available for adjusting a service line on a contract?
  - id: ContractServiceAdjustmentsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for contract service adjustments
    question: What user-defined fields exist for adjusting a service line on a contract?
  phrasing_ops: 4
  slug: kaseya-contractserviceadjustmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceBundleAdjustments API from Kaseya — 4 operation(s) for contractservicebundleadjustments.
  name: Kaseya Contract Service Bundle Adjustments API
  phrasing_intents:
  - id: ContractServiceBundleAdjustments_CreateEntity
    intent: Adjust a service bundle price on a contract
    question: How do I change the unit price of a service bundle on a contract?
  - id: ContractServiceBundleAdjustments_QueryEntityInformation
    intent: Get bundle adjustment entity info
    question: What fields and relationships does the service bundle adjustment entity have?
  - id: ContractServiceBundleAdjustments_QueryFieldDefinitions
    intent: List bundle adjustment fields
    question: Which fields make up a service bundle adjustment record?
  - id: ContractServiceBundleAdjustments_QueryUserDefinedFieldDefinitions
    intent: List bundle adjustment custom fields
    question: What custom fields are set up on service bundle adjustments?
  phrasing_ops: 4
  slug: kaseya-contractservicebundleadjustments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceBundleAdjustmentsChild API from Kaseya — 4 operation(s) for contractservicebundleadjustmentschild.
  name: Kaseya Contract Service Bundle Adjustments Child API
  phrasing_intents:
  - id: ContractServiceBundleAdjustmentsChild_CreateEntity
    intent: Adjust a service bundle price on a contract
    question: How do I change the unit price of a service bundle on a contract?
  - id: ContractServiceBundleAdjustmentsChild_QueryEntityInformation
    intent: Get service bundle adjustment fields for a contract
    question: What fields can I set on a service bundle adjustment?
  - id: ContractServiceBundleAdjustmentsChild_QueryFieldDefinitions
    intent: List service bundle adjustment field definitions
    question: What field definitions exist for service bundle adjustments on a contract?
  - id: ContractServiceBundleAdjustmentsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on service bundle adjustments
    question: What user-defined fields can I set on a service bundle adjustment?
  phrasing_ops: 4
  slug: kaseya-contractservicebundleadjustmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceBundles API from Kaseya — 6 operation(s) for contractservicebundles.
  name: Kaseya Contract Service Bundles API
  phrasing_intents:
  - id: ContractServiceBundles_UrlParameterQuery
    intent: Search contract service bundles by name
    question: How do I find service bundles by name using the GET search?
  - id: ContractServiceBundles_Query
    intent: Search contract service bundles with a POST body
    question: Can I filter service bundles with a POST body search?
  - id: ContractServiceBundles_QueryItem
    intent: Get a contract service bundle
    question: How do I look up one service bundle by ID?
  - id: ContractServiceBundles_UrlParameterQueryCount
    intent: Count contract service bundles by name
    question: How many service bundles match a name?
  - id: ContractServiceBundles_QueryCount
    intent: Count contract service bundles with a POST body
    question: Can I get a record count of filtered service bundles?
  - id: ContractServiceBundles_QueryEntityInformation
    intent: Get service bundle entity info
    question: What fields are defined on the contract service bundle entity?
  - id: ContractServiceBundles_QueryFieldDefinitions
    intent: List service bundle field definitions
    question: Which fields make up a contract service bundle?
  - id: ContractServiceBundles_QueryUserDefinedFieldDefinitions
    intent: List service bundle user-defined fields
    question: What custom user-defined fields exist on contract service bundles?
  phrasing_ops: 8
  slug: kaseya-contractservicebundles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceBundlesChild API from Kaseya — 5 operation(s) for contractservicebundleschild.
  name: Kaseya Contract Service Bundles Child API
  phrasing_intents:
  - id: ContractServiceBundlesChild_Query
    intent: List service bundles on a contract
    question: What service bundles are included on a contract?
  - id: ContractServiceBundlesChild_UpdateEntity
    intent: Replace a contract service bundle line item
    question: How do I change the unit price on a service bundle line item?
  - id: ContractServiceBundlesChild_CreateEntity
    intent: Add a service bundle line item to a contract
    question: How do I add a new service bundle to a contract?
  - id: ContractServiceBundlesChild_PatchEntity
    intent: Change a contract service bundle line item
    question: Can I raise the unit price on one service bundle line item?
  - id: ContractServiceBundlesChild_QueryItem
    intent: Get one contract service bundle line item
    question: What unit price is set on a specific service bundle line item?
  - id: ContractServiceBundlesChild_QueryEntityInformation
    intent: Get the service bundle entity definition
    question: What fields does a contract service bundle line item have?
  - id: ContractServiceBundlesChild_QueryFieldDefinitions
    intent: List fields of a contract service bundle
    question: Which fields can I set on a contract service bundle line item?
  - id: ContractServiceBundlesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on a contract service bundle
    question: What user-defined fields are set on a contract service bundle line item?
  phrasing_ops: 8
  slug: kaseya-contractservicebundleschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceBundleUnits API from Kaseya — 6 operation(s) for contractservicebundleunits.
  name: Kaseya Contract Service Bundle Units API
  phrasing_intents:
  - id: ContractServiceBundleUnits_UrlParameterQuery
    intent: Search contract service bundle units
    question: How do I find service bundle units matching a search term?
  - id: ContractServiceBundleUnits_Query
    intent: Query contract service bundle units
    question: Can I filter contract service bundle units with a JSON filter?
  - id: ContractServiceBundleUnits_QueryItem
    intent: Get a contract service bundle unit
    question: How do I look up one service bundle unit by ID?
  - id: ContractServiceBundleUnits_UrlParameterQueryCount
    intent: Count contract service bundle units
    question: How many service bundle units match a search term?
  - id: ContractServiceBundleUnits_QueryCount
    intent: Count service bundle units
    question: How many service bundle units are on a contract?
  - id: ContractServiceBundleUnits_QueryEntityInformation
    intent: Get service bundle unit entity information
    question: What does the API say about the contract service bundle unit entity itself?
  - id: ContractServiceBundleUnits_QueryFieldDefinitions
    intent: List service bundle unit field definitions
    question: What standard fields make up a contract service bundle unit?
  - id: ContractServiceBundleUnits_QueryUserDefinedFieldDefinitions
    intent: List service bundle unit user-defined fields
    question: Which user-defined fields exist on service bundle units?
  phrasing_ops: 8
  slug: kaseya-contractservicebundleunits-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceBundleUnitsChild API from Kaseya — 5 operation(s) for contractservicebundleunitschild.
  name: Kaseya Contract Service Bundle Units Child API
  phrasing_intents:
  - id: ContractServiceBundleUnitsChild_Query
    intent: List service bundle units on a contract
    question: What service bundle units are included in a contract?
  - id: ContractServiceBundleUnitsChild_QueryItem
    intent: Get a unit of a service bundle on a contract
    question: How do I see one unit of a service bundle that's part of a contract?
  - id: ContractServiceBundleUnitsChild_QueryEntityInformation
    intent: Get service bundle unit entity info
    question: What entity type and fields does the service bundle unit table use?
  - id: ContractServiceBundleUnitsChild_QueryFieldDefinitions
    intent: List service bundle unit fields
    question: Which fields are available on service bundle units?
  - id: ContractServiceBundleUnitsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on service bundle units
    question: Which user-defined fields exist on service bundle units?
  phrasing_ops: 5
  slug: kaseya-contractservicebundleunitschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServices API from Kaseya — 6 operation(s) for contractservices.
  name: Kaseya Contract Services API
  phrasing_intents:
  - id: ContractServices_UrlParameterQuery
    intent: Search contract service records by URL parameters
    question: How do I find contract service records using a search string in the URL?
  - id: ContractServices_Query
    intent: Search contract service records with a POST body
    question: Can I send a filter as a JSON body to search contract services?
  - id: ContractServices_QueryItem
    intent: Get one contract service record
    question: How do I look up a single contract service record by ID?
  - id: ContractServices_UrlParameterQueryCount
    intent: Count contract service records by URL parameters
    question: How many contract service records match a search string?
  - id: ContractServices_QueryCount
    intent: Count contract service records with a POST body
    question: Can I count contract service records with a filter in the request body?
  - id: ContractServices_QueryEntityInformation
    intent: Get entity information for the contract services API
    question: What types of entities does the contract services API know about?
  - id: ContractServices_QueryFieldDefinitions
    intent: List the fields available to contract services
    question: Which fields are available for contract records?
  - id: ContractServices_QueryUserDefinedFieldDefinitions
    intent: List user defined field definitions for contract services
    question: Which user defined fields exist for contracts?
  phrasing_ops: 8
  slug: kaseya-contractservices-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServicesChild API from Kaseya — 5 operation(s) for contractserviceschild.
  name: Kaseya Contract Services Child API
  phrasing_intents:
  - id: ContractServicesChild_Query
    intent: List services on a contract
    question: What services are included in a contract?
  - id: ContractServicesChild_UpdateEntity
    intent: Replace a contract service line item
    question: How do I overwrite a service line item on a contract?
  - id: ContractServicesChild_CreateEntity
    intent: Add a service line item to a contract
    question: How do I add a new service line to a contract?
  - id: ContractServicesChild_PatchEntity
    intent: Change a contract service line item
    question: Can I change just the unit price of a contract service?
  - id: ContractServicesChild_QueryItem
    intent: Get one contract service line item
    question: What unit price is set on a specific contract service?
  - id: ContractServicesChild_QueryEntityInformation
    intent: Get contract service field definitions
    question: Which fields can I set on a contract service line item?
  - id: ContractServicesChild_QueryFieldDefinitions
    intent: List contract service fields
    question: What are the field names for contract service line items?
  - id: ContractServicesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined contract service fields
    question: Which user-defined fields exist on contract service line items?
  phrasing_ops: 8
  slug: kaseya-contractserviceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceUnits API from Kaseya — 6 operation(s) for contractserviceunits.
  name: Kaseya Contract Service Units API
  phrasing_intents:
  - id: ContractServiceUnits_UrlParameterQuery
    intent: Search contract service units by name
    question: How do I find contract service units whose name matches a search term?
  - id: ContractServiceUnits_Query
    intent: Search contract service units with a POST body
    question: Can I filter contract service units with a POST body instead of a query string?
  - id: ContractServiceUnits_QueryItem
    intent: Get one contract service unit
    question: How do I look up a single contract service unit by ID?
  - id: ContractServiceUnits_UrlParameterQueryCount
    intent: Count contract service units by name
    question: How many contract service units match a given name?
  - id: ContractServiceUnits_QueryCount
    intent: Count contract service units by filter
    question: How many contract service units meet a particular filter condition?
  - id: ContractServiceUnits_QueryEntityInformation
    intent: Get contract service unit entity information
    question: What does the contract service units entity support in Autotask PSA?
  - id: ContractServiceUnits_QueryFieldDefinitions
    intent: List contract service unit field definitions
    question: Which standard fields exist on contract service units?
  - id: ContractServiceUnits_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for service units
    question: What custom user-defined fields have been set up on contract service units?
  phrasing_ops: 8
  slug: kaseya-contractserviceunits-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractServiceUnitsChild API from Kaseya — 5 operation(s) for contractserviceunitschild.
  name: Kaseya Contract Service Units Child API
  phrasing_intents:
  - id: ContractServiceUnitsChild_Query
    intent: List a contract's service units
    question: What service units are included in a contract?
  - id: ContractServiceUnitsChild_QueryItem
    intent: Get one service unit on a contract
    question: How do I read a single service unit line on a contract?
  - id: ContractServiceUnitsChild_QueryEntityInformation
    intent: Get service unit entity info for a contract
    question: What entity information does the service unit table on a contract have?
  - id: ContractServiceUnitsChild_QueryFieldDefinitions
    intent: List service unit field definitions
    question: What fields make up a contract service unit?
  - id: ContractServiceUnitsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined service unit fields
    question: Which user-defined fields exist on contract service units?
  phrasing_ops: 5
  slug: kaseya-contractserviceunitschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractTicketPurchases API from Kaseya — 6 operation(s) for contractticketpurchases.
  name: Kaseya Contract Ticket Purchases API
  phrasing_intents:
  - id: ContractTicketPurchases_UrlParameterQuery
    intent: Search contract ticket purchases by text
    question: How do I find contract ticket purchases that match a keyword?
  - id: ContractTicketPurchases_Query
    intent: Search contract ticket purchases with a POST body
    question: Can I filter contract ticket purchases with a POST body and a filter expression?
  - id: ContractTicketPurchases_QueryItem
    intent: Get one contract ticket purchase
    question: How do I look up a single contract ticket purchase by ID?
  - id: ContractTicketPurchases_UrlParameterQueryCount
    intent: Count contract ticket purchases matching text
    question: How many contract ticket purchases match a keyword?
  - id: ContractTicketPurchases_QueryCount
    intent: Count contract ticket purchases by filter
    question: How many contract ticket purchases satisfy a filter expression I send in the request body?
  - id: ContractTicketPurchases_QueryEntityInformation
    intent: Get entity information for contract ticket purchases
    question: What does the entity information for contract ticket purchases describe?
  - id: ContractTicketPurchases_QueryFieldDefinitions
    intent: List field definitions for contract ticket purchases
    question: Which fields can I query on contract ticket purchases?
  - id: ContractTicketPurchases_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for contract ticket purchases
    question: What custom fields exist on contract ticket purchases?
  phrasing_ops: 8
  slug: kaseya-contractticketpurchases-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ContractTicketPurchasesChild API from Kaseya — 5 operation(s) for contractticketpurchaseschild.
  name: Kaseya Contract Ticket Purchases Child API
  phrasing_intents:
  - id: ContractTicketPurchasesChild_Query
    intent: List ticket purchases on a contract
    question: How many tickets were purchased under a contract?
  - id: ContractTicketPurchasesChild_UpdateEntity
    intent: Replace a contract's ticket purchase record
    question: Can I overwrite an existing ticket purchase record on a contract?
  - id: ContractTicketPurchasesChild_CreateEntity
    intent: Add a ticket purchase to a contract
    question: How do I record a new batch of tickets bought under a contract?
  - id: ContractTicketPurchasesChild_PatchEntity
    intent: Change a contract's ticket purchase record
    question: Can I mark an existing ticket purchase as paid without replacing it?
  - id: ContractTicketPurchasesChild_QueryItem
    intent: Get one contract ticket purchase
    question: What are the details of a specific ticket purchase on a contract?
  - id: ContractTicketPurchasesChild_QueryEntityInformation
    intent: Get the contract ticket purchase entity definition
    question: What fields does the contract ticket purchase entity have?
  - id: ContractTicketPurchasesChild_QueryFieldDefinitions
    intent: List fields of the contract ticket purchase entity
    question: Which fields make up a contract ticket purchase record?
  - id: ContractTicketPurchasesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for contract ticket purchases
    question: What custom fields exist on contract ticket purchases?
  phrasing_ops: 8
  slug: kaseya-contractticketpurchaseschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The CopilotConfiguration API from Kaseya — 2 operation(s) for copilotconfiguration.
  name: Kaseya Copilot Configuration API
  phrasing_intents:
  - id: GetCopilotConfigurations
    intent: List Copilot configurations
    question: Which Copilot modules are enabled in my BMS instance?
  - id: PostCopilotConfiguration
    intent: Enable or set a Copilot module
    question: How do I turn on a Copilot module for my BMS instance?
  - id: PutCopilotConfiguration
    intent: Update a Copilot configuration
    question: Can I change the value of one Copilot module setting?
  phrasing_ops: 3
  slug: kaseya-copilotconfiguration-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Countries API from Kaseya — 7 operation(s) for countries.
  name: Kaseya Countries API
  phrasing_intents:
  - id: Countries_UrlParameterQuery
    intent: Find a country by name using a GET query
    question: How do I look up a country by its name with a simple GET request?
  - id: Countries_Query
    intent: Search countries with a POST body filter
    question: Can I filter countries with a complex filter expression in a POST body?
  - id: Countries_QueryItem
    intent: Get a country by ID
    question: How do I fetch one country's details by its ID?
  - id: Countries_UrlParameterQueryCount
    intent: Count countries matching a name with a GET query
    question: How many countries match a given name in a GET request?
  - id: Countries_QueryCount
    intent: Count countries matching a filter with a POST body
    question: How do I count countries that match a filter without returning the records?
  - id: Countries_UpdateEntity
    intent: Update a country's address and invoice settings
    question: How do I set a country as the default country?
  - id: Countries_PatchEntity
    intent: Partially update a country record
    question: Can I change just a country's name or code without resending the whole record?
  - id: Countries_QueryEntityInformation
    intent: Get general info about the Countries entity
    question: What general information does the Countries entity expose in Autotask?
  phrasing_ops: 10
  slug: kaseya-countries-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Currencies API from Kaseya — 7 operation(s) for currencies.
  name: Kaseya Currencies API
  phrasing_intents:
  - id: Currencies_UrlParameterQuery
    intent: Search currencies by name
    question: How do I find a currency by its name using the GET search?
  - id: Currencies_Query
    intent: Search currencies with a POST body
    question: Can I filter currencies with a POST body search?
  - id: Currencies_QueryItem
    intent: Get a currency by ID
    question: How do I fetch one currency by its ID?
  - id: Currencies_UrlParameterQueryCount
    intent: Count currencies by name
    question: How many currencies match a given name?
  - id: Currencies_QueryCount
    intent: Count currencies using a POST body filter
    question: How many currency records match a filter I send in a POST body?
  - id: Currencies_UpdateEntity
    intent: Replace a currency record
    question: How do I overwrite a currency's exchange rate and symbol?
  - id: Currencies_PatchEntity
    intent: Change a currency's fields
    question: Can I change just a currency's exchange rate without resending the rest?
  - id: Currencies_QueryEntityInformation
    intent: Get currency entity information
    question: What general information does the PSA expose about the currency entity?
  phrasing_ops: 10
  slug: kaseya-currencies-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Dashboard API from Kaseya — 18 operation(s) for dashboard.
  name: Kaseya Dashboard API
  phrasing_intents:
  - id: GetTicketsCountByBasicStatus
    intent: Count service desk tickets by basic status
    question: How many service desk tickets are open versus closed right now?
  - id: GetTicketsCountByPriority
    intent: Count service desk tickets by priority
    question: How many high-priority tickets are open in service desk?
  - id: GetTicketsCountByAssigneePriority
    intent: Count tickets assigned to each technician by priority
    question: Which technician has the most high-priority tickets assigned?
  - id: GetTimeLoggedByTechnician
    intent: Get time logged by technician
    question: How much time have my technicians logged on tickets?
  - id: GetTicketsDue
    intent: List service desk tickets due soon
    question: Which service desk tickets are due today or tomorrow?
  - id: GetTicketsCountByStatus
    intent: Count service desk tickets by status
    question: How many service desk tickets are in each status?
  - id: GetTicketsUpcoming
    intent: List upcoming service desk tickets
    question: What service desk tickets are coming up this week?
  - id: GetTicketsCountByQueue
    intent: Count service desk tickets by queue
    question: How many tickets are in each service desk queue?
  phrasing_ops: 18
  slug: kaseya-dashboard-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DeletedTaskActivityLogs API from Kaseya — 6 operation(s) for deletedtaskactivitylogs.
  name: Kaseya Deleted Task Activity Logs API
  phrasing_intents:
  - id: DeletedTaskActivityLogs_UrlParameterQuery
    intent: Search deleted task activity logs
    question: How do I find deleted task activity logs by a search term?
  - id: DeletedTaskActivityLogs_Query
    intent: Query deleted task activity logs
    question: Can I query deleted task activity logs with a filter and include fields?
  - id: DeletedTaskActivityLogs_QueryItem
    intent: Get a deleted task activity log
    question: How do I look up one deleted task activity log by ID?
  - id: DeletedTaskActivityLogs_UrlParameterQueryCount
    intent: Count deleted task activity logs
    question: How many deleted task activity logs match a search term?
  - id: DeletedTaskActivityLogs_QueryCount
    intent: Count deleted task activity logs with a filter
    question: How many deleted task activity logs fit a filter I define in the request body?
  - id: DeletedTaskActivityLogs_QueryEntityInformation
    intent: Get deleted task activity log entity info
    question: What does the deleted task activity log entity look like in Autotask?
  - id: DeletedTaskActivityLogs_QueryFieldDefinitions
    intent: List fields of deleted task activity logs
    question: Which standard fields are available on deleted task activity logs?
  - id: DeletedTaskActivityLogs_QueryUserDefinedFieldDefinitions
    intent: List user defined fields on deleted task activity logs
    question: What user defined fields exist on deleted task activity log records?
  phrasing_ops: 8
  slug: kaseya-deletedtaskactivitylogs-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DeletedTicketActivityLogs API from Kaseya — 6 operation(s) for deletedticketactivitylogs.
  name: Kaseya Deleted Ticket Activity Logs API
  phrasing_intents:
  - id: DeletedTicketActivityLogs_UrlParameterQuery
    intent: Search deleted ticket activity logs
    question: How do I search deleted ticket activity logs by keyword?
  - id: DeletedTicketActivityLogs_Query
    intent: Search deleted ticket activity logs with a body filter
    question: Can I filter deleted ticket activity logs with a POST body filter?
  - id: DeletedTicketActivityLogs_QueryItem
    intent: Get one deleted ticket activity log
    question: How do I fetch a single deleted ticket activity log by ID?
  - id: DeletedTicketActivityLogs_UrlParameterQueryCount
    intent: Count deleted ticket activity logs matching a search
    question: How many deleted ticket activity logs match a keyword?
  - id: DeletedTicketActivityLogs_QueryCount
    intent: Count deleted ticket activity logs by filter
    question: How many ticket activity logs have been deleted in Autotask?
  - id: DeletedTicketActivityLogs_QueryEntityInformation
    intent: Get deleted ticket activity log entity information
    question: What does the deleted ticket activity log entity support in Autotask?
  - id: DeletedTicketActivityLogs_QueryFieldDefinitions
    intent: List fields of deleted ticket activity logs
    question: What standard fields are on deleted ticket activity logs?
  - id: DeletedTicketActivityLogs_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of deleted ticket activity logs
    question: Which user-defined fields exist on deleted ticket activity logs?
  phrasing_ops: 8
  slug: kaseya-deletedticketactivitylogs-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DeletedTicketLogs API from Kaseya — 6 operation(s) for deletedticketlogs.
  name: Kaseya Deleted Ticket Logs API
  phrasing_intents:
  - id: DeletedTicketLogs_UrlParameterQuery
    intent: Search deleted ticket logs by text
    question: How do I search deleted ticket logs for a keyword?
  - id: DeletedTicketLogs_Query
    intent: Query deleted ticket logs with a filter
    question: How do I filter deleted ticket logs with a query?
  - id: DeletedTicketLogs_QueryItem
    intent: Get one deleted ticket log
    question: How do I look up a single deleted ticket log by ID?
  - id: DeletedTicketLogs_UrlParameterQueryCount
    intent: Count deleted ticket logs by text
    question: How many deleted ticket logs match a keyword?
  - id: DeletedTicketLogs_QueryCount
    intent: Count deleted ticket logs by filter
    question: How many deleted ticket logs match a structured filter expression?
  - id: DeletedTicketLogs_QueryEntityInformation
    intent: Get deleted ticket log entity information
    question: What does the deleted ticket logs entity support, according to its metadata?
  - id: DeletedTicketLogs_QueryFieldDefinitions
    intent: List standard fields of deleted ticket logs
    question: Which standard fields does a deleted ticket log record have?
  - id: DeletedTicketLogs_QueryUserDefinedFieldDefinitions
    intent: List custom fields of deleted ticket logs
    question: What custom fields are defined on deleted ticket logs?
  phrasing_ops: 8
  slug: kaseya-deletedticketlogs-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Departments API from Kaseya — 8 operation(s) for departments.
  name: Kaseya Departments API
  phrasing_intents:
  - id: Departments_UrlParameterQuery
    intent: Search departments with a GET search
    question: How do I find departments by a search term using a URL parameter?
  - id: Departments_Query
    intent: Search departments with a POST body
    question: Can I send a department search filter in a POST body?
  - id: Departments_QueryItem
    intent: Get one department
    question: How do I look up a single department by ID?
  - id: Departments_UrlParameterQueryCount
    intent: Count departments with a GET search
    question: How many departments match a search term?
  - id: Departments_QueryCount
    intent: Count departments with a POST filter query
    question: How many departments in my Kaseya account match a filter I send in a POST body?
  - id: Departments_UpdateEntity
    intent: Replace a department
    question: How do I overwrite a department's name and number?
  - id: Departments_CreateEntity
    intent: Create a department
    question: How do I add a new department?
  - id: Departments_PatchEntity
    intent: Change a department
    question: How do I change just a department's name?
  phrasing_ops: 12
  slug: kaseya-departments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentAttachmentsChild API from Kaseya — 2 operation(s) for documentattachmentschild.
  name: Kaseya Document Attachments Child API
  phrasing_intents:
  - id: DocumentAttachmentsChild_Query
    intent: List attachments of a document
    question: What files are attached to a given document?
  - id: DocumentAttachmentsChild_CreateEntity
    intent: Attach a file to a document
    question: How do I attach a file to a document?
  - id: DocumentAttachmentsChild_QueryItem
    intent: Get one document attachment
    question: How do I fetch a single attachment on a document?
  - id: DocumentAttachmentsChild_DeleteEntity
    intent: Remove an attachment from a document
    question: How do I remove a file from a document?
  phrasing_ops: 4
  slug: kaseya-documentattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentChecklistItems API from Kaseya — 6 operation(s) for documentchecklistitems.
  name: Kaseya Document Checklist Items API
  phrasing_intents:
  - id: DocumentChecklistItems_UrlParameterQuery
    intent: Search document checklist items by text
    question: How do I find document checklist items that mention a keyword?
  - id: DocumentChecklistItems_Query
    intent: Search document checklist items with a POST body
    question: Can I filter document checklist items with a POST body query?
  - id: DocumentChecklistItems_QueryItem
    intent: Get one document checklist item
    question: How do I look up a single document checklist item by ID?
  - id: DocumentChecklistItems_UrlParameterQueryCount
    intent: Count document checklist items by text
    question: How many document checklist items match a keyword?
  - id: DocumentChecklistItems_QueryCount
    intent: Count checklist items matching a POST filter
    question: What's the total number of checklist items that fit a JSON filter in my Autotask PSA?
  - id: DocumentChecklistItems_QueryEntityInformation
    intent: Get the document checklist items entity
    question: What is the GUID of the document checklist items entity?
  - id: DocumentChecklistItems_QueryFieldDefinitions
    intent: List document checklist item field definitions
    question: Which fields does the document checklist item entity define?
  - id: DocumentChecklistItems_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of checklist items
    question: Which user-defined fields are on document checklist items?
  phrasing_ops: 8
  slug: kaseya-documentchecklistitems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentChecklistItemsChild API from Kaseya — 5 operation(s) for documentchecklistitemschild.
  name: Kaseya Document Checklist Items Child API
  phrasing_intents:
  - id: DocumentChecklistItemsChild_Query
    intent: List checklist items on a document
    question: What checklist items are on a document?
  - id: DocumentChecklistItemsChild_UpdateEntity
    intent: Replace a document checklist item
    question: How do I replace a checklist item on a document?
  - id: DocumentChecklistItemsChild_CreateEntity
    intent: Add a checklist item to a document
    question: How do I add a new checklist item to a document?
  - id: DocumentChecklistItemsChild_PatchEntity
    intent: Update a document checklist item
    question: Can I mark a required checklist item as important?
  - id: DocumentChecklistItemsChild_QueryItem
    intent: Get one document checklist item
    question: What is the name and position of a specific checklist item on a document?
  - id: DocumentChecklistItemsChild_DeleteEntity
    intent: Delete a document checklist item
    question: How do I remove a checklist item from a document?
  - id: DocumentChecklistItemsChild_QueryEntityInformation
    intent: Get document checklist item metadata
    question: What metadata does the document checklist item entity have?
  - id: DocumentChecklistItemsChild_QueryFieldDefinitions
    intent: List document checklist item fields
    question: Which fields can a document checklist item have?
  phrasing_ops: 9
  slug: kaseya-documentchecklistitemschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentChecklistLibraries API from Kaseya — 4 operation(s) for documentchecklistlibraries.
  name: Kaseya Document Checklist Libraries API
  phrasing_intents:
  - id: DocumentChecklistLibraries_CreateEntity
    intent: Create a document checklist library
    question: How do I create a library of document checklists?
  - id: DocumentChecklistLibraries_QueryEntityInformation
    intent: Get document checklist library entity info
    question: What is the entity information for the document checklist library?
  - id: DocumentChecklistLibraries_QueryFieldDefinitions
    intent: List document checklist library fields
    question: What fields does the document checklist library entity have?
  - id: DocumentChecklistLibraries_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on checklist libraries
    question: Which user-defined fields exist on document checklist libraries?
  phrasing_ops: 4
  slug: kaseya-documentchecklistlibraries-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentChecklistLibrariesChild API from Kaseya — 4 operation(s) for documentchecklistlibrarieschild.
  name: Kaseya Document Checklist Libraries Child API
  phrasing_intents:
  - id: DocumentChecklistLibrariesChild_CreateEntity
    intent: Add a checklist library to a document
    question: How do I attach a checklist library to a document?
  - id: DocumentChecklistLibrariesChild_QueryEntityInformation
    intent: Get checklist library info for a document
    question: What checklist libraries are attached to a document?
  - id: DocumentChecklistLibrariesChild_QueryFieldDefinitions
    intent: List checklist library fields for a document
    question: Which fields does a document's checklist library support?
  - id: DocumentChecklistLibrariesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for a document's checklist library
    question: Which user-defined fields are set up for a document's checklist library?
  phrasing_ops: 4
  slug: kaseya-documentchecklistlibrarieschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentConfigurationItemAssociations API from Kaseya — 6 operation(s) for documentconfigurationitemassociations.
  name: Kaseya Document Configuration Item Associations API
  phrasing_intents:
  - id: DocumentConfigurationItemAssociations_UrlParameterQuery
    intent: Search document configuration item associations
    question: How do I find document configuration item associations by a search term?
  - id: DocumentConfigurationItemAssociations_Query
    intent: Search document configuration item associations with a body
    question: Can I filter document configuration item associations with a POST body?
  - id: DocumentConfigurationItemAssociations_QueryItem
    intent: Get one document configuration item association
    question: How do I look up a single document configuration item association by id?
  - id: DocumentConfigurationItemAssociations_UrlParameterQueryCount
    intent: Count document configuration item associations
    question: How many document configuration item associations match a search?
  - id: DocumentConfigurationItemAssociations_QueryCount
    intent: Count document CI associations matching a filter body
    question: How many document configuration item associations does a filter in the request body match?
  - id: DocumentConfigurationItemAssociations_QueryEntityInformation
    intent: Describe the document CI association entity
    question: What metadata does the document configuration item association entity expose?
  - id: DocumentConfigurationItemAssociations_QueryFieldDefinitions
    intent: List standard fields of document CI associations
    question: Which standard fields are defined on document configuration item associations?
  - id: DocumentConfigurationItemAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of document CI associations
    question: Which custom fields are defined on document item associations?
  phrasing_ops: 8
  slug: kaseya-documentconfigurationitemassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentConfigurationItemAssociationsChild API from Kaseya — 5 operation(s) for documentconfigurationitemassociationschild.
  name: Kaseya Document Configuration Item Associations Child API
  phrasing_intents:
  - id: DocumentConfigurationItemAssociationsChild_Query
    intent: List configuration item associations on a document
    question: Which configuration items are associated with a document?
  - id: DocumentConfigurationItemAssociationsChild_CreateEntity
    intent: Associate a configuration item with a document
    question: How do I link a configuration item to a document?
  - id: DocumentConfigurationItemAssociationsChild_QueryItem
    intent: Get one configuration item association on a document
    question: What configuration item does a specific association link to?
  - id: DocumentConfigurationItemAssociationsChild_DeleteEntity
    intent: Remove a configuration item association from a document
    question: How do I unlink a configuration item from a document?
  - id: DocumentConfigurationItemAssociationsChild_QueryEntityInformation
    intent: Get metadata about the configuration item association entity
    question: What is the entity information for configuration item associations on a document?
  - id: DocumentConfigurationItemAssociationsChild_QueryFieldDefinitions
    intent: List fields of the configuration item association entity
    question: Which fields does a configuration item association have?
  - id: DocumentConfigurationItemAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for document associations
    question: Which user-defined fields are set on document configuration item associations?
  phrasing_ops: 7
  slug: kaseya-documentconfigurationitemassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentConfigurationItemCategoryAssociations API from Kaseya — 6 operation(s) for documentconfigurationitemcategoryassociations.
  name: Kaseya Document Configuration Item Category Associations API
  phrasing_intents:
  - id: DocumentConfigurationItemCategoryAssociations_UrlParameterQuery
    intent: Search document category associations by text
    question: How do I find document configuration item category associations that match a keyword?
  - id: DocumentConfigurationItemCategoryAssociations_Query
    intent: Search document category associations with a POST body
    question: Can I filter document category associations with a POST body search?
  - id: DocumentConfigurationItemCategoryAssociations_QueryItem
    intent: Get one document category association
    question: How do I look up a single document category association by ID?
  - id: DocumentConfigurationItemCategoryAssociations_UrlParameterQueryCount
    intent: Count document category associations by text
    question: How many document category associations match a keyword?
  - id: DocumentConfigurationItemCategoryAssociations_QueryCount
    intent: Count item category associations
    question: How many associations link document configuration items to categories?
  - id: DocumentConfigurationItemCategoryAssociations_QueryEntityInformation
    intent: Get the item category associations entity
    question: What is the entity information for item category associations?
  - id: DocumentConfigurationItemCategoryAssociations_QueryFieldDefinitions
    intent: List fields of item category associations
    question: What fields make up a document configuration item category association?
  - id: DocumentConfigurationItemCategoryAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on associations
    question: Which user-defined fields exist on item category associations?
  phrasing_ops: 8
  slug: kaseya-documentconfigurationitemcategoryassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentConfigurationItemCategoryAssociationsChild API from Kaseya — 5 operation(s) for documentconfigurationitemcategoryassociationschild.
  name: Kaseya Document Configuration Item Category Associations Child API
  phrasing_intents:
  - id: DocumentConfigurationItemCategoryAssociationsChild_Query
    intent: List document configuration item category associations
    question: Which installed product categories are associated with a document's configuration item categories?
  - id: DocumentConfigurationItemCategoryAssociationsChild_CreateEntity
    intent: Associate a category with a document's configuration items
    question: How do I link an installed product category to a document's configuration items?
  - id: DocumentConfigurationItemCategoryAssociationsChild_QueryItem
    intent: Get one document category association
    question: What installed product category is linked to a specific category association on a document?
  - id: DocumentConfigurationItemCategoryAssociationsChild_DeleteEntity
    intent: Remove a document category association
    question: How do I unlink a category from a document's configuration items?
  - id: DocumentConfigurationItemCategoryAssociationsChild_QueryEntityInformation
    intent: Get the category association entity definition
    question: What fields does a document configuration item category association have?
  - id: DocumentConfigurationItemCategoryAssociationsChild_QueryFieldDefinitions
    intent: List category association fields
    question: Which fields make up a document configuration item category association?
  - id: DocumentConfigurationItemCategoryAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of category associations
    question: What user-defined fields exist on document configuration item category associations?
  phrasing_ops: 7
  slug: kaseya-documentconfigurationitemcategoryassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentNotes API from Kaseya — 6 operation(s) for documentnotes.
  name: Kaseya Document Notes API
  phrasing_intents:
  - id: DocumentNotes_UrlParameterQuery
    intent: Search document notes by text
    question: How do I find document notes that mention a keyword?
  - id: DocumentNotes_Query
    intent: Query document notes with a filter
    question: Can I filter document notes with a JSON body?
  - id: DocumentNotes_QueryItem
    intent: Get a document note
    question: How do I read one document note by ID?
  - id: DocumentNotes_UrlParameterQueryCount
    intent: Count document notes by text
    question: How many document notes contain a given keyword?
  - id: DocumentNotes_QueryCount
    intent: Count document notes matching a JSON filter
    question: How many document notes match a filter I send in a JSON body?
  - id: DocumentNotes_QueryEntityInformation
    intent: Get the document notes entity definition
    question: What does the document notes record type look like overall?
  - id: DocumentNotes_QueryFieldDefinitions
    intent: List standard fields on document notes
    question: Which standard fields can I query on document notes?
  - id: DocumentNotes_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on document notes
    question: Which user-defined fields exist on document notes?
  phrasing_ops: 8
  slug: kaseya-documentnotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentNotesChild API from Kaseya — 5 operation(s) for documentnoteschild.
  name: Kaseya Document Notes Child API
  phrasing_intents:
  - id: DocumentNotesChild_Query
    intent: List notes on a document
    question: What notes have been added to a document?
  - id: DocumentNotesChild_UpdateEntity
    intent: Replace a document note
    question: How do I overwrite an existing note on a document?
  - id: DocumentNotesChild_CreateEntity
    intent: Add a note to a document
    question: How do I add a note to a document?
  - id: DocumentNotesChild_PatchEntity
    intent: Change a document note
    question: How do I edit an existing note on a document?
  - id: DocumentNotesChild_QueryItem
    intent: Get one document note
    question: What does a specific note on a document say?
  - id: DocumentNotesChild_DeleteEntity
    intent: Delete a document note
    question: How do I remove a note from a document?
  - id: DocumentNotesChild_QueryEntityInformation
    intent: Get document note field definitions
    question: Which fields can a document note have?
  - id: DocumentNotesChild_QueryFieldDefinitions
    intent: List document note fields
    question: What fields make up a document note?
  phrasing_ops: 9
  slug: kaseya-documentnoteschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentPlainTextContent API from Kaseya — 6 operation(s) for documentplaintextcontent.
  name: Kaseya Document Plain Text Content API
  phrasing_intents:
  - id: DocumentPlainTextContent_UrlParameterQuery
    intent: Search document plain text content by keyword
    question: How do I find documents whose plain text contains a keyword?
  - id: DocumentPlainTextContent_Query
    intent: Search document plain text content with a POST body
    question: Can I send a filter in a POST body to search document text?
  - id: DocumentPlainTextContent_QueryItem
    intent: Get one document's plain text content
    question: How do I read the plain text of a single document?
  - id: DocumentPlainTextContent_UrlParameterQueryCount
    intent: Count documents matching a keyword
    question: How many documents contain a given keyword?
  - id: DocumentPlainTextContent_QueryCount
    intent: Count documents matching a filter
    question: Can I get a document count instead of the documents?
  - id: DocumentPlainTextContent_QueryEntityInformation
    intent: Get document plain text content entity info
    question: What does the entity information for document plain text content tell me?
  - id: DocumentPlainTextContent_QueryFieldDefinitions
    intent: List document plain text content fields
    question: What are the standard fields on the document plain text content entity?
  - id: DocumentPlainTextContent_QueryUserDefinedFieldDefinitions
    intent: List document plain text content custom fields
    question: Which user-defined fields exist on the document plain text content entity?
  phrasing_ops: 8
  slug: kaseya-documentplaintextcontent-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentPlainTextContentChild API from Kaseya — 5 operation(s) for documentplaintextcontentchild.
  name: Kaseya Document Plain Text Content Child API
  phrasing_intents:
  - id: DocumentPlainTextContentChild_Query
    intent: Get the plain text content of a document
    question: How do I read the plain text content of a document?
  - id: DocumentPlainTextContentChild_UpdateEntity
    intent: Replace a document's plain text content
    question: How do I overwrite the plain text content of a document?
  - id: DocumentPlainTextContentChild_PatchEntity
    intent: Change part of a document's plain text content
    question: How do I edit just part of a document's text?
  - id: DocumentPlainTextContentChild_QueryItem
    intent: Get one plain text content item of a document
    question: How do I read a single text item inside a document?
  - id: DocumentPlainTextContentChild_QueryEntityInformation
    intent: Get document plain text content metadata
    question: What metadata is stored on a document's plain text content?
  - id: DocumentPlainTextContentChild_QueryFieldDefinitions
    intent: List plain text content field definitions
    question: Which fields make up a document's plain text content?
  - id: DocumentPlainTextContentChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined text content fields
    question: What user-defined fields exist on document plain text content?
  phrasing_ops: 7
  slug: kaseya-documentplaintextcontentchild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Documents API from Kaseya — 6 operation(s) for documents.
  name: Kaseya Documents API
  phrasing_intents:
  - id: Documents_UrlParameterQuery
    intent: Search documents with a GET query
    question: How do I search documents by a keyword using a GET request?
  - id: Documents_Query
    intent: Search documents with a POST body
    question: Can I send a document search filter in a POST body?
  - id: Documents_QueryItem
    intent: Get one document by ID
    question: How do I fetch a single document by its ID?
  - id: Documents_UrlParameterQueryCount
    intent: Count documents matching a search
    question: How many documents match my search criteria in the documents entity?
  - id: Documents_QueryCount
    intent: Count documents with a POST body
    question: Can I count documents using a POST body filter?
  - id: Documents_QueryEntityInformation
    intent: Get document entity information
    question: What information does the document entity expose in the data model?
  - id: Documents_QueryFieldDefinitions
    intent: List document fields
    question: What are the standard fields on documents?
  - id: Documents_QueryUserDefinedFieldDefinitions
    intent: List user-defined document fields
    question: What custom fields exist on documents?
  phrasing_ops: 8
  slug: kaseya-documents-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentsChild API from Kaseya — 5 operation(s) for documentschild.
  name: Kaseya Documents Child API
  phrasing_intents:
  - id: DocumentsChild_Query
    intent: List documents in a document category
    question: How do I list the documents stored in a particular document category?
  - id: DocumentsChild_UpdateEntity
    intent: Replace a document in a category
    question: How do I overwrite an existing document record in a category?
  - id: DocumentsChild_CreateEntity
    intent: Add a document to a category
    question: How do I add a new document to a document category?
  - id: DocumentsChild_PatchEntity
    intent: Change fields of a document in a category
    question: How do I change just the keywords of a document in a category?
  - id: DocumentsChild_QueryItem
    intent: Get one document in a category
    question: How do I fetch a single document from a document category?
  - id: DocumentsChild_DeleteEntity
    intent: Delete a document from a category
    question: How do I delete a document from a document category?
  - id: DocumentsChild_QueryEntityInformation
    intent: Get document category entity information
    question: What entity information does the document category object expose?
  - id: DocumentsChild_QueryFieldDefinitions
    intent: List document category field definitions
    question: Which fields make up a document category record?
  phrasing_ops: 9
  slug: kaseya-documentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentTagAssociations API from Kaseya — 6 operation(s) for documenttagassociations.
  name: Kaseya Document Tag Associations API
  phrasing_intents:
  - id: DocumentTagAssociations_UrlParameterQuery
    intent: Search document tag associations by text
    question: How do I find document tag associations that match a search term?
  - id: DocumentTagAssociations_Query
    intent: Search document tag associations with a POST body
    question: Can I send a complex filter for document tag associations in a POST body?
  - id: DocumentTagAssociations_QueryItem
    intent: Get one document tag association
    question: How do I look up a single document tag association by ID?
  - id: DocumentTagAssociations_UrlParameterQueryCount
    intent: Count document tag associations matching a search
    question: How many document tag associations match a given search term?
  - id: DocumentTagAssociations_QueryCount
    intent: Count document tag associations by POST filter
    question: What's the total of document tag associations that pass a structured filter sent in the request body?
  - id: DocumentTagAssociations_QueryEntityInformation
    intent: Get document tag association entity information
    question: What entity information does the Autotask PSA expose for document tag associations?
  - id: DocumentTagAssociations_QueryFieldDefinitions
    intent: List document tag association field definitions
    question: What are the standard fields on a document tag association?
  - id: DocumentTagAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on document tag associations
    question: Which custom fields are on document tag associations?
  phrasing_ops: 8
  slug: kaseya-documenttagassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentTagAssociationsChild API from Kaseya — 5 operation(s) for documenttagassociationschild.
  name: Kaseya Document Tag Associations Child API
  phrasing_intents:
  - id: DocumentTagAssociationsChild_Query
    intent: List tag associations on a document
    question: Which tags are attached to a particular document?
  - id: DocumentTagAssociationsChild_CreateEntity
    intent: Attach a tag to a document
    question: How do I tag a document with a specific tag?
  - id: DocumentTagAssociationsChild_QueryItem
    intent: Get one tag association on a document
    question: What does a single tag association on a document contain?
  - id: DocumentTagAssociationsChild_DeleteEntity
    intent: Remove a tag from a document
    question: How do I untag a document?
  - id: DocumentTagAssociationsChild_QueryEntityInformation
    intent: Get document tag association metadata
    question: What is the metadata for the document tag association entity?
  - id: DocumentTagAssociationsChild_QueryFieldDefinitions
    intent: List fields of document tag associations
    question: What fields make up a document tag association?
  - id: DocumentTagAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of document tag associations
    question: Which user-defined fields exist on document tag associations?
  phrasing_ops: 7
  slug: kaseya-documenttagassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentTicketAssociations API from Kaseya — 6 operation(s) for documentticketassociations.
  name: Kaseya Document Ticket Associations API
  phrasing_intents:
  - id: DocumentTicketAssociations_UrlParameterQuery
    intent: Search document ticket associations by URL
    question: How do I find document ticket associations matching a search term?
  - id: DocumentTicketAssociations_Query
    intent: Search document ticket associations with a POST body
    question: Can I filter document ticket associations with a POST body?
  - id: DocumentTicketAssociations_QueryItem
    intent: Get one document ticket association
    question: How do I look up a single document ticket association by ID?
  - id: DocumentTicketAssociations_UrlParameterQueryCount
    intent: Count document ticket associations by URL
    question: How many document ticket associations match a search term?
  - id: DocumentTicketAssociations_QueryCount
    intent: Count document-ticket links with a POST query
    question: How many document-to-ticket links match a filter I send in a POST body?
  - id: DocumentTicketAssociations_QueryEntityInformation
    intent: Get document-ticket association entity info
    question: What general entity information is available for document ticket associations?
  - id: DocumentTicketAssociations_QueryFieldDefinitions
    intent: List standard fields on document-ticket links
    question: Which standard fields does a document ticket association have?
  - id: DocumentTicketAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on document-ticket links
    question: Which user-defined fields exist on document ticket associations?
  phrasing_ops: 8
  slug: kaseya-documentticketassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentTicketAssociationsChild API from Kaseya — 5 operation(s) for documentticketassociationschild.
  name: Kaseya Document Ticket Associations Child API
  phrasing_intents:
  - id: DocumentTicketAssociationsChild_Query
    intent: List ticket associations for a document
    question: Which tickets are linked to a document?
  - id: DocumentTicketAssociationsChild_CreateEntity
    intent: Link a ticket to a document
    question: How do I attach a ticket to a document?
  - id: DocumentTicketAssociationsChild_QueryItem
    intent: Get one ticket association on a document
    question: What ticket is linked to a specific association on a document?
  - id: DocumentTicketAssociationsChild_DeleteEntity
    intent: Unlink a ticket from a document
    question: How do I unlink a ticket from a document?
  - id: DocumentTicketAssociationsChild_QueryEntityInformation
    intent: Get ticket association metadata for a document
    question: What does the ticket association entity look like for a document?
  - id: DocumentTicketAssociationsChild_QueryFieldDefinitions
    intent: List fields on document ticket associations
    question: Which fields can I set on a ticket association for a document?
  - id: DocumentTicketAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on document ticket associations
    question: Which custom fields exist on document ticket associations?
  phrasing_ops: 7
  slug: kaseya-documentticketassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentToArticleAssociations API from Kaseya — 6 operation(s) for documenttoarticleassociations.
  name: Kaseya Document To Article Associations API
  phrasing_intents:
  - id: DocumentToArticleAssociations_UrlParameterQuery
    intent: Search document-to-article associations by text
    question: Which knowledge base articles are linked to a given document?
  - id: DocumentToArticleAssociations_Query
    intent: Search document-to-article associations with a POST body
    question: Can I filter document-to-article associations with a POST body?
  - id: DocumentToArticleAssociations_QueryItem
    intent: Get one document-to-article association
    question: What does a single document-to-article association record contain?
  - id: DocumentToArticleAssociations_UrlParameterQueryCount
    intent: Count document-to-article associations by text
    question: How many article associations match a search term?
  - id: DocumentToArticleAssociations_QueryCount
    intent: Count document-to-article associations with a POST body
    question: Can I count article associations with a POST body?
  - id: DocumentToArticleAssociations_QueryEntityInformation
    intent: Get the article association entity definition
    question: What does the article association entity look like?
  - id: DocumentToArticleAssociations_QueryFieldDefinitions
    intent: List fields on article associations
    question: Which fields can I set on article associations?
  - id: DocumentToArticleAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on article associations
    question: What user-defined fields exist on article associations?
  phrasing_ops: 8
  slug: kaseya-documenttoarticleassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentToArticleAssociationsChild API from Kaseya — 5 operation(s) for documenttoarticleassociationschild.
  name: Kaseya Document To Article Associations Child API
  phrasing_intents:
  - id: DocumentToArticleAssociationsChild_Query
    intent: List article associations for a document
    question: Which knowledge base articles are linked to a given document?
  - id: DocumentToArticleAssociationsChild_CreateEntity
    intent: Link a knowledge article to a document
    question: How do I attach a knowledge base article to a document?
  - id: DocumentToArticleAssociationsChild_QueryItem
    intent: Get one article association on a document
    question: What knowledge article is linked to a specific article association on a document?
  - id: DocumentToArticleAssociationsChild_DeleteEntity
    intent: Unlink a knowledge article from a document
    question: How do I unlink a knowledge article from a document?
  - id: DocumentToArticleAssociationsChild_QueryEntityInformation
    intent: Get the article association entity definition
    question: What fields does the article association entity have?
  - id: DocumentToArticleAssociationsChild_QueryFieldDefinitions
    intent: List fields of the article association entity
    question: Which fields make up an article association record?
  - id: DocumentToArticleAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of article associations
    question: What user-defined fields are set on article associations?
  phrasing_ops: 7
  slug: kaseya-documenttoarticleassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentToDocumentAssociations API from Kaseya — 6 operation(s) for documenttodocumentassociations.
  name: Kaseya Document To Document Associations API
  phrasing_intents:
  - id: DocumentToDocumentAssociations_UrlParameterQuery
    intent: Search document associations by URL parameter
    question: Can I search document associations with a simple URL parameter?
  - id: DocumentToDocumentAssociations_Query
    intent: Search document associations with a POST body
    question: Can I filter document associations with a POST body?
  - id: DocumentToDocumentAssociations_QueryItem
    intent: Get one document association
    question: Can I look up a single document association by ID?
  - id: DocumentToDocumentAssociations_UrlParameterQueryCount
    intent: Count document associations by URL parameter
    question: How many document associations match a search term?
  - id: DocumentToDocumentAssociations_QueryCount
    intent: Count document to document associations
    question: How many document associations are linked to a particular document?
  - id: DocumentToDocumentAssociations_QueryEntityInformation
    intent: Get document association entity information
    question: What entity information does the document to document associations resource expose?
  - id: DocumentToDocumentAssociations_QueryFieldDefinitions
    intent: List fields of document associations
    question: Which fields make up a document to document association record?
  - id: DocumentToDocumentAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on document associations
    question: Which custom fields are defined on document associations?
  phrasing_ops: 8
  slug: kaseya-documenttodocumentassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DocumentToDocumentAssociationsChild API from Kaseya — 5 operation(s) for documenttodocumentassociationschild.
  name: Kaseya Document To Document Associations Child API
  phrasing_intents:
  - id: DocumentToDocumentAssociationsChild_Query
    intent: List documents linked to a document
    question: Which documents are linked to a given document?
  - id: DocumentToDocumentAssociationsChild_CreateEntity
    intent: Link a document to another document
    question: How do I link one document to another?
  - id: DocumentToDocumentAssociationsChild_QueryItem
    intent: Get one document association
    question: What does a single document association link look like?
  - id: DocumentToDocumentAssociationsChild_DeleteEntity
    intent: Unlink a document from a document
    question: How do I unlink a document from its parent?
  - id: DocumentToDocumentAssociationsChild_QueryEntityInformation
    intent: Get document association entity info
    question: What is the entity type of document associations?
  - id: DocumentToDocumentAssociationsChild_QueryFieldDefinitions
    intent: List fields of document associations
    question: Which fields make up a document association?
  - id: DocumentToDocumentAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of document associations
    question: What user-defined fields exist on document associations?
  phrasing_ops: 7
  slug: kaseya-documenttodocumentassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The DomainRegistrars API from Kaseya — 7 operation(s) for domainregistrars.
  name: Kaseya Domain Registrars API
  phrasing_intents:
  - id: DomainRegistrars_UrlParameterQuery
    intent: Search domain registrar records by URL parameter
    question: How do I find domain registrar records matching a search term using query parameters?
  - id: DomainRegistrars_Query
    intent: Search domain registrar records with a POST body
    question: Can I search domain registrar records with a filter and include fields in a POST body?
  - id: DomainRegistrars_QueryItem
    intent: Get one domain registrar record
    question: How do I look up a single domain registrar record by ID?
  - id: DomainRegistrars_UrlParameterQueryCount
    intent: Count domain registrar records by URL parameter
    question: How many domain registrar records match a search term when counted by URL parameter?
  - id: DomainRegistrars_QueryCount
    intent: Count domain registrar records with a POST body
    question: Can I count domain registrar records with a filter in a POST body?
  - id: DomainRegistrars_UpdateEntity
    intent: Replace a domain registrar record
    question: How do I replace a domain registrar record's name and URL?
  - id: DomainRegistrars_CreateEntity
    intent: Create a domain registrar record
    question: How do I add a new registrar to the domain registrar list?
  - id: DomainRegistrars_PatchEntity
    intent: Change a domain registrar record
    question: Can I change just the URL of an existing domain registrar record?
  phrasing_ops: 11
  slug: kaseya-domainregistrars-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Employees API from Kaseya — 2 operation(s) for employees.
  name: Kaseya Employees API
  phrasing_intents:
  - id: GetEmployeesLookup
    intent: Look up employees by ID or name
    question: How do I find an employee's record by their ID?
  - id: GetEmployeesListSearchSelect
    intent: Search employees for a dropdown
    question: How do I find employees to pick from a dropdown?
  phrasing_ops: 2
  slug: kaseya-employees-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Etilize API from Kaseya — 4 operation(s) for etilize.
  name: Kaseya Etilize API
  phrasing_intents:
  - id: SearchProducts
    intent: Search Etilize products
    question: How do I search Etilize products by manufacturer number?
  - id: GetEtilizeProduct
    intent: Get an Etilize product
    question: How do I look up one Etilize product by its ID?
  - id: GetDistributorsPricing
    intent: Get distributor pricing for a product
    question: What does a distributor charge for a product with a given manufacturer number?
  - id: GetDistributorsIntegrationsStatus
    intent: Check Etilize distributor integrations
    question: Are my distributor integrations with Etilize up to date?
  phrasing_ops: 4
  slug: kaseya-etilize-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ExpenseItemAttachments API from Kaseya — 5 operation(s) for expenseitemattachments.
  name: Kaseya Expense Item Attachments API
  phrasing_intents:
  - id: ExpenseItemAttachments_QueryEntityInformation
    intent: Get expense item attachment entity information
    question: What object type is an expense item attachment?
  - id: ExpenseItemAttachments_QueryFieldDefinitions
    intent: Get expense item attachment field definitions
    question: Which fields make up an expense item attachment?
  - id: ExpenseItemAttachments_UrlParameterQuery
    intent: Search expense item attachments by URL
    question: How do I find expense item attachments matching a search term in the URL?
  - id: ExpenseItemAttachments_Query
    intent: Query expense item attachments with a body filter
    question: Can I filter expense item attachments with a JSON body filter?
  - id: ExpenseItemAttachments_QueryItem
    intent: Get an expense item attachment
    question: How do I fetch one expense item attachment by ID?
  - id: ExpenseItemAttachments_UrlParameterQueryCount
    intent: Count expense item attachments by URL
    question: How many expense item attachments match a search term in the URL?
  - id: ExpenseItemAttachments_QueryCount
    intent: Count expense item attachments using a JSON filter
    question: How many expense item attachments match a JSON filter in the request body?
  phrasing_ops: 7
  slug: kaseya-expenseitemattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ExpenseItemAttachmentsChild API from Kaseya — 2 operation(s) for expenseitemattachmentschild.
  name: Kaseya Expense Item Attachments Child API
  phrasing_intents:
  - id: ExpenseItemAttachmentsChild_Query
    intent: List attachments on an expense item
    question: What receipts or files are attached to an expense item?
  - id: ExpenseItemAttachmentsChild_CreateEntity
    intent: Attach a file to an expense item
    question: How do I upload a receipt onto an expense item?
  - id: ExpenseItemAttachmentsChild_QueryItem
    intent: Get one attachment on an expense item
    question: Can I fetch a single attachment on an expense item?
  - id: ExpenseItemAttachmentsChild_DeleteEntity
    intent: Delete an attachment from an expense item
    question: How do I remove a receipt from an expense item?
  phrasing_ops: 4
  slug: kaseya-expenseitemattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ExpenseItemsChild API from Kaseya — 5 operation(s) for expenseitemschild.
  name: Kaseya Expense Items Child API
  phrasing_intents:
  - id: ExpenseItemsChild_Query
    intent: List expense items on an expense report
    question: What line items are on a given expense report?
  - id: ExpenseItemsChild_UpdateEntity
    intent: Replace an expense item on a report
    question: How do I overwrite an entire expense line item on a report?
  - id: ExpenseItemsChild_CreateEntity
    intent: Add an expense item to a report
    question: How do I add a meal or travel expense to an expense report?
  - id: ExpenseItemsChild_PatchEntity
    intent: Change an expense item on a report
    question: Can I mark an expense item as reimbursable without resending the whole item?
  - id: ExpenseItemsChild_QueryItem
    intent: Get one expense item on a report
    question: What category and amount are on a specific expense line item?
  - id: ExpenseItemsChild_QueryEntityInformation
    intent: Get expense item field definitions
    question: Which fields can I set on an expense item?
  - id: ExpenseItemsChild_QueryFieldDefinitions
    intent: List fields of expense items for an expense
    question: What fields are available for the items in an expense?
  - id: ExpenseItemsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined expense item fields
    question: Which user-defined fields exist on expense items?
  phrasing_ops: 8
  slug: kaseya-expenseitemschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ExpenseReportAttachments API from Kaseya — 5 operation(s) for expensereportattachments.
  name: Kaseya Expense Report Attachments API
  phrasing_intents:
  - id: ExpenseReportAttachments_QueryEntityInformation
    intent: Get entity information for expense report attachments
    question: Which entity information is available for expense report attachments?
  - id: ExpenseReportAttachments_QueryFieldDefinitions
    intent: List fields of expense report attachments
    question: What fields make up the expense report attachments entity?
  - id: ExpenseReportAttachments_UrlParameterQuery
    intent: Search expense report attachments by URL parameter
    question: How do I search expense report attachments by a keyword in the URL?
  - id: ExpenseReportAttachments_Query
    intent: Search expense report attachments with a body filter
    question: Can I filter expense report attachments with a JSON body?
  - id: ExpenseReportAttachments_QueryItem
    intent: Get one expense report attachment
    question: Can I fetch a single expense report attachment by ID?
  - id: ExpenseReportAttachments_UrlParameterQueryCount
    intent: Count expense report attachments by URL parameter
    question: How many expense report attachments match a keyword in the URL?
  - id: ExpenseReportAttachments_QueryCount
    intent: Count expense report attachments using a JSON filter
    question: How many expense report attachments are there when I send a JSON query body?
  phrasing_ops: 7
  slug: kaseya-expensereportattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ExpenseReportAttachmentsChild API from Kaseya — 2 operation(s) for expensereportattachmentschild.
  name: Kaseya Expense Report Attachments Child API
  phrasing_intents:
  - id: ExpenseReportAttachmentsChild_Query
    intent: List attachments on an expense report
    question: What receipts or files are attached to an expense report?
  - id: ExpenseReportAttachmentsChild_CreateEntity
    intent: Attach a file to an expense report
    question: How do I upload a receipt to an expense report?
  - id: ExpenseReportAttachmentsChild_QueryItem
    intent: Get one expense report attachment
    question: What are the details of a single attachment on an expense report?
  - id: ExpenseReportAttachmentsChild_DeleteEntity
    intent: Delete an expense report attachment
    question: How do I remove a receipt from an expense report?
  phrasing_ops: 4
  slug: kaseya-expensereportattachmentschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The ExpenseSheets API from Kaseya — 2 operation(s) for expensesheets.
  name: Kaseya Expense Sheets API
  phrasing_intents:
  - id: GetExpenseSheetsLookups
    intent: Get expense sheet lookup values
    question: What status and period values can I use when creating an expense sheet?
  - id: PostExpenseSheet
    intent: Create an expense sheet
    question: How do I submit an expense sheet for a user?
  phrasing_ops: 2
  slug: kaseya-expensesheets-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The HardwareAsset API from Kaseya — 6 operation(s) for hardwareasset.
  name: Kaseya Hardware Asset API
  phrasing_intents:
  - id: GetHardwareAssetTickets
    intent: List tickets for a hardware asset
    question: What tickets are open against a particular computer?
  - id: GetHardwareAssetsListSearchSelect
    intent: Search hardware assets for a dropdown
    question: Can I pick a computer from a dropdown that matches a serial number?
  - id: GetHardwareAsset
    intent: Get a hardware asset
    question: What are the details of one computer in the hardware asset list?
  - id: PutHardwareAsset
    intent: Update a hardware asset
    question: Can I change the contact or location on an existing computer?
  - id: PostHardwareAsset
    intent: Add a hardware asset
    question: How do I add a new computer to the hardware asset list?
  - id: DeleteHardwareAsset
    intent: Delete a hardware asset
    question: Can I remove a computer from the hardware asset list?
  - id: GetDeviceStatus
    intent: Check a hardware asset's status
    question: Is a particular computer online and responding?
  phrasing_ops: 7
  slug: kaseya-hardwareasset-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Holidays API from Kaseya — 6 operation(s) for holidays.
  name: Kaseya Holidays API
  phrasing_intents:
  - id: Holidays_UrlParameterQuery
    intent: Search holidays by text
    question: Which holidays match a keyword search?
  - id: Holidays_Query
    intent: Query holidays with a filter
    question: How do I find holidays that match a filter?
  - id: Holidays_QueryItem
    intent: Get a holiday by ID
    question: How do I look up one holiday by its ID?
  - id: Holidays_UrlParameterQueryCount
    intent: Count holidays matching a keyword
    question: How many holidays match a keyword search?
  - id: Holidays_QueryCount
    intent: Count holidays using a JSON query body
    question: How many holidays are there in Autotask PSA that fit a structured filter?
  - id: Holidays_QueryEntityInformation
    intent: Get holidays entity information
    question: What does the holidays entity look like in Autotask PSA?
  - id: Holidays_QueryFieldDefinitions
    intent: List holiday entity field definitions
    question: Which fields does the holidays entity support?
  - id: Holidays_QueryUserDefinedFieldDefinitions
    intent: List holiday user-defined field definitions
    question: What custom fields exist on the holidays entity?
  phrasing_ops: 8
  slug: kaseya-holidays-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The HolidaysChild API from Kaseya — 5 operation(s) for holidayschild.
  name: Kaseya Holidays Child API
  phrasing_intents:
  - id: HolidaysChild_Query
    intent: List holidays in a holiday set
    question: What public holidays are defined in a given holiday set?
  - id: HolidaysChild_UpdateEntity
    intent: Replace a holiday in a holiday set
    question: How do I replace a holiday in a holiday set with a new name?
  - id: HolidaysChild_CreateEntity
    intent: Add a holiday to a holiday set
    question: How do I add a new public holiday to a holiday set?
  - id: HolidaysChild_PatchEntity
    intent: Change a holiday in a holiday set
    question: Can I change just the name of a holiday in a holiday set?
  - id: HolidaysChild_QueryItem
    intent: Get one holiday from a holiday set
    question: What date and name does a specific holiday in a holiday set have?
  - id: HolidaysChild_DeleteEntity
    intent: Remove a holiday from a holiday set
    question: How do I remove a holiday from a holiday set?
  - id: HolidaysChild_QueryEntityInformation
    intent: Get metadata about the holiday set entity
    question: What metadata does the holiday set entity have?
  - id: HolidaysChild_QueryFieldDefinitions
    intent: List the fields of the holiday set entity
    question: Which fields does the holiday set entity have?
  phrasing_ops: 9
  slug: kaseya-holidayschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The HolidaySets API from Kaseya — 7 operation(s) for holidaysets.
  name: Kaseya Holiday Sets API
  phrasing_intents:
  - id: HolidaySets_UrlParameterQuery
    intent: Search holiday sets by name
    question: How do I find holiday sets whose name matches a keyword?
  - id: HolidaySets_Query
    intent: Search holiday sets with a POST body
    question: Can I filter holiday sets with a POST body and include fields?
  - id: HolidaySets_QueryItem
    intent: Get a holiday set
    question: How do I look up one holiday set by ID?
  - id: HolidaySets_DeleteEntity
    intent: Delete a holiday set
    question: How do I delete a holiday set?
  - id: HolidaySets_UrlParameterQueryCount
    intent: Count holiday sets by name
    question: How many holiday sets match a keyword?
  - id: HolidaySets_QueryCount
    intent: Count holiday sets using a filter body
    question: What is the total number of holiday sets in Autotask PSA that fit my filter criteria?
  - id: HolidaySets_UpdateEntity
    intent: Replace a holiday set
    question: How do I overwrite a holiday set's name and description?
  - id: HolidaySets_CreateEntity
    intent: Create a holiday set
    question: How do I create a new holiday set?
  phrasing_ops: 12
  slug: kaseya-holidaysets-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The IntegrationVendorInsights API from Kaseya — 7 operation(s) for integrationvendorinsights.
  name: Kaseya Integration Vendor Insights API
  phrasing_intents:
  - id: IntegrationVendorInsights_UrlParameterQuery
    intent: Search vendor insights by keyword
    question: How do I find vendor insights that mention a keyword?
  - id: IntegrationVendorInsights_Query
    intent: Query vendor insights with a filter
    question: Can I filter vendor insights by category or status?
  - id: IntegrationVendorInsights_QueryItem
    intent: Get one vendor insight
    question: How do I look up a single vendor insight by ID?
  - id: IntegrationVendorInsights_DeleteEntity
    intent: Delete a vendor insight
    question: How do I delete a vendor insight I no longer need?
  - id: IntegrationVendorInsights_UrlParameterQueryCount
    intent: Count vendor insights matching a keyword
    question: How many vendor insights mention a given keyword?
  - id: IntegrationVendorInsights_QueryCount
    intent: Count vendor insights with a body filter
    question: How many vendor insights match a structured filter I send in the request body?
  - id: IntegrationVendorInsights_UpdateEntity
    intent: Replace a vendor insight
    question: How do I overwrite a vendor insight's title and category?
  - id: IntegrationVendorInsights_CreateEntity
    intent: Create a vendor insight
    question: How do I add a new vendor insight with a title and URL?
  phrasing_ops: 12
  slug: kaseya-integrationvendorinsights-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The IntegrationVendorWidgets API from Kaseya — 7 operation(s) for integrationvendorwidgets.
  name: Kaseya Integration Vendor Widgets API
  phrasing_intents:
  - id: IntegrationVendorWidgets_UrlParameterQuery
    intent: Search integration vendor widgets by URL parameter
    question: How do I search integration vendor widgets using only URL parameters?
  - id: IntegrationVendorWidgets_Query
    intent: Query integration vendor widgets with a POST body
    question: Can I query integration vendor widgets with a filter and field list in the request body?
  - id: IntegrationVendorWidgets_QueryItem
    intent: Get one integration vendor widget
    question: How do I fetch a single integration vendor widget by ID?
  - id: IntegrationVendorWidgets_DeleteEntity
    intent: Delete an integration vendor widget
    question: How do I delete an integration vendor widget?
  - id: IntegrationVendorWidgets_UrlParameterQueryCount
    intent: Count integration vendor widgets by URL parameter
    question: How many integration vendor widgets match a search term in the URL?
  - id: IntegrationVendorWidgets_QueryCount
    intent: Count records exposed by vendor widgets
    question: How many records does an integration vendor's widget expose?
  - id: IntegrationVendorWidgets_UpdateEntity
    intent: Replace an integration vendor widget
    question: How do I fully replace an integration vendor widget's title and width?
  - id: IntegrationVendorWidgets_CreateEntity
    intent: Create an integration vendor widget
    question: How do I add a new widget to the integration vendor widgets list?
  phrasing_ops: 12
  slug: kaseya-integrationvendorwidgets-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InternalLocations API from Kaseya — 6 operation(s) for internallocations.
  name: Kaseya Internal Locations API
  phrasing_intents:
  - id: InternalLocations_UrlParameterQuery
    intent: Search internal locations by name
    question: How do I find an internal location by its name?
  - id: InternalLocations_Query
    intent: Search internal locations with a POST body
    question: Can I filter internal locations with a POST body?
  - id: InternalLocations_QueryItem
    intent: Get an internal location
    question: How do I look up one internal location by ID?
  - id: InternalLocations_UrlParameterQueryCount
    intent: Count internal locations by name
    question: How many internal locations match a name?
  - id: InternalLocations_QueryCount
    intent: Count internal locations with a POST filter
    question: How many internal locations satisfy a JSON filter I send in the request body?
  - id: InternalLocations_QueryEntityInformation
    intent: Get internal locations entity information
    question: What does the entity information for internal locations say about what the object supports?
  - id: InternalLocations_QueryFieldDefinitions
    intent: List internal location field definitions
    question: What are the standard field definitions on internal locations?
  - id: InternalLocations_QueryUserDefinedFieldDefinitions
    intent: List internal location user defined fields
    question: What user defined fields exist on internal locations?
  phrasing_ops: 8
  slug: kaseya-internallocations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InternalLocationWithBusinessHours API from Kaseya — 7 operation(s) for internallocationwithbusinesshours.
  name: Kaseya Internal Location With Business Hours API
  phrasing_intents:
  - id: InternalLocationWithBusinessHours_UrlParameterQuery
    intent: Search internal locations by name
    question: How do I find an internal location by its name?
  - id: InternalLocationWithBusinessHours_Query
    intent: Query internal locations with a body filter
    question: Can I filter internal locations with a POST body?
  - id: InternalLocationWithBusinessHours_QueryItem
    intent: Get one internal location with business hours
    question: What hours does a specific internal location work?
  - id: InternalLocationWithBusinessHours_UrlParameterQueryCount
    intent: Count internal locations by name
    question: How many internal locations match a name?
  - id: InternalLocationWithBusinessHours_QueryCount
    intent: Count internal locations with business hours
    question: How many internal locations track business hours?
  - id: InternalLocationWithBusinessHours_UpdateEntity
    intent: Replace an internal location's business hours
    question: Can I overwrite all business hours for an internal location?
  - id: InternalLocationWithBusinessHours_CreateEntity
    intent: Create an internal location with business hours
    question: How do I add a new internal location with its hours?
  - id: InternalLocationWithBusinessHours_PatchEntity
    intent: Update selected fields of an internal location
    question: Can I change just the hours of an internal location?
  phrasing_ops: 11
  slug: kaseya-internallocationwithbusinesshours-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryItemSerialNumbers API from Kaseya — 6 operation(s) for inventoryitemserialnumbers.
  name: Kaseya Inventory Item Serial Numbers API
  phrasing_intents:
  - id: InventoryItemSerialNumbers_UrlParameterQuery
    intent: Search inventory serial numbers by keyword
    question: How do I find inventory serial numbers whose description contains a keyword?
  - id: InventoryItemSerialNumbers_Query
    intent: Search inventory serial numbers with a POST body
    question: Can I filter inventory serial numbers with a POST body and a filter expression?
  - id: InventoryItemSerialNumbers_QueryItem
    intent: Get one inventory serial number
    question: How do I look up a single inventory serial number by ID?
  - id: InventoryItemSerialNumbers_UrlParameterQueryCount
    intent: Count inventory serial numbers matching a keyword
    question: How many inventory serial numbers match a keyword?
  - id: InventoryItemSerialNumbers_QueryCount
    intent: Count serial numbers for inventory items
    question: How many serial numbers are recorded for my inventory items?
  - id: InventoryItemSerialNumbers_QueryEntityInformation
    intent: Get details about the serial numbers entity
    question: What fields can I query on inventory item serial numbers?
  - id: InventoryItemSerialNumbers_QueryFieldDefinitions
    intent: Get field definitions for serial numbers
    question: Which standard fields does the inventory item serial numbers entity define?
  - id: InventoryItemSerialNumbers_QueryUserDefinedFieldDefinitions
    intent: Get user-defined field definitions for serial numbers
    question: What user-defined fields exist on inventory item serial numbers?
  phrasing_ops: 8
  slug: kaseya-inventoryitemserialnumbers-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryItemSerialNumbersChild API from Kaseya — 5 operation(s) for inventoryitemserialnumberschild.
  name: Kaseya Inventory Item Serial Numbers Child API
  phrasing_intents:
  - id: InventoryItemSerialNumbersChild_Query
    intent: List serial numbers for an inventory item
    question: What serial numbers are recorded for a particular inventory item?
  - id: InventoryItemSerialNumbersChild_UpdateEntity
    intent: Replace an inventory item's serial number record
    question: How do I overwrite an existing serial number record on an inventory item?
  - id: InventoryItemSerialNumbersChild_CreateEntity
    intent: Add a serial number to an inventory item
    question: How do I record a new serial number on an inventory item?
  - id: InventoryItemSerialNumbersChild_PatchEntity
    intent: Change a serial number on an inventory item
    question: Can I change just the serial number on an inventory item without replacing the whole record?
  - id: InventoryItemSerialNumbersChild_QueryItem
    intent: Get one serial number record for an item
    question: What does a specific serial number record on an inventory item contain?
  - id: InventoryItemSerialNumbersChild_QueryEntityInformation
    intent: Get serial number entity information for an item
    question: What entity information is available for an inventory item's serial numbers?
  - id: InventoryItemSerialNumbersChild_QueryFieldDefinitions
    intent: Get field definitions for an item's serial numbers
    question: Which fields make up an inventory item's serial number records?
  - id: InventoryItemSerialNumbersChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined field definitions for serial numbers
    question: Which user-defined fields can I store against an inventory item's serial numbers?
  phrasing_ops: 8
  slug: kaseya-inventoryitemserialnumberschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryStockedItems API from Kaseya — 6 operation(s) for inventorystockeditems.
  name: Kaseya Inventory Stocked Items API
  phrasing_intents:
  - id: InventoryStockedItems_UrlParameterQuery
    intent: Search stocked inventory items by keyword
    question: How do I find stocked inventory items by keyword?
  - id: InventoryStockedItems_Query
    intent: Query stocked inventory items with a filter
    question: Can I filter stocked inventory items with a JSON filter?
  - id: InventoryStockedItems_QueryItem
    intent: Get one stocked inventory item
    question: How do I look up a single stocked inventory item by ID?
  - id: InventoryStockedItems_UrlParameterQueryCount
    intent: Count stocked inventory items by keyword
    question: How many stocked inventory items match a keyword?
  - id: InventoryStockedItems_QueryCount
    intent: Count stocked inventory items
    question: How many stocked inventory items match a filter?
  - id: InventoryStockedItems_QueryEntityInformation
    intent: Get stocked items entity information
    question: What does the entity information for stocked inventory items include?
  - id: InventoryStockedItems_QueryFieldDefinitions
    intent: List stocked items field definitions
    question: Which standard fields exist on stocked inventory items?
  - id: InventoryStockedItems_QueryUserDefinedFieldDefinitions
    intent: List stocked items user-defined field definitions
    question: What user-defined fields exist on stocked inventory items?
  phrasing_ops: 8
  slug: kaseya-inventorystockeditems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryStockedItemsAdd API from Kaseya — 3 operation(s) for inventorystockeditemsadd.
  name: Kaseya Inventory Stocked Items Add API
  phrasing_intents:
  - id: InventoryStockedItemsAdd_QueryEntityInformation
    intent: Get stocked items add entity info
    question: What object is the stocked items add entity built on in Autotask?
  - id: InventoryStockedItemsAdd_QueryFieldDefinitions
    intent: List field definitions for stocked items add
    question: Which standard fields does the stocked items add entity define?
  - id: InventoryStockedItemsAdd_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for stocked items add
    question: What custom fields can I set on a stocked item add?
  phrasing_ops: 3
  slug: kaseya-inventorystockeditemsadd-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryStockedItemsAddChild API from Kaseya — 4 operation(s) for inventorystockeditemsaddchild.
  name: Kaseya Inventory Stocked Items Add Child API
  phrasing_intents:
  - id: InventoryStockedItemsAddChild_CreateEntity
    intent: Add a stocked item to an inventory product
    question: How do I add a new stocked item to an inventory product?
  - id: InventoryStockedItemsAddChild_QueryEntityInformation
    intent: Get the stocked item form for an inventory product
    question: What fields does the stocked item form for an inventory product have?
  - id: InventoryStockedItemsAddChild_QueryFieldDefinitions
    intent: List the stocked item fields for an inventory product
    question: Which fields are required when adding a stocked item to an inventory product?
  - id: InventoryStockedItemsAddChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for stocked items
    question: What user-defined fields exist on the stocked item form?
  phrasing_ops: 4
  slug: kaseya-inventorystockeditemsaddchild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryStockedItemsChild API from Kaseya — 5 operation(s) for inventorystockeditemschild.
  name: Kaseya Inventory Stocked Items Child API
  phrasing_intents:
  - id: InventoryStockedItemsChild_Query
    intent: List stocked items for an inventory product
    question: What stock is held for each item in an inventory product?
  - id: InventoryStockedItemsChild_UpdateEntity
    intent: Replace stocked item inventory
    question: How do I overwrite a stocked item's inventory record for a parent product?
  - id: InventoryStockedItemsChild_PatchEntity
    intent: Patch stocked item inventory
    question: How do I change only the on-hand units of an inventory stocked item?
  - id: InventoryStockedItemsChild_QueryItem
    intent: Get one stocked item of an inventory product
    question: What are the on-hand and reserved units of a specific stocked item?
  - id: InventoryStockedItemsChild_QueryEntityInformation
    intent: Get stocked item entity information
    question: What fields does the stocked item entity have?
  - id: InventoryStockedItemsChild_QueryFieldDefinitions
    intent: List stocked item field definitions
    question: Which fields can I set on an inventory product stocked item?
  - id: InventoryStockedItemsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined stocked item fields
    question: What user-defined fields exist on inventory product stocked items?
  phrasing_ops: 7
  slug: kaseya-inventorystockeditemschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryStockedItemsRemove API from Kaseya — 3 operation(s) for inventorystockeditemsremove.
  name: Kaseya Inventory Stocked Items Remove API
  phrasing_intents:
  - id: InventoryStockedItemsRemove_QueryEntityInformation
    intent: Get the stocked items remove entity
    question: What fields can inventory stocked items removals have?
  - id: InventoryStockedItemsRemove_QueryFieldDefinitions
    intent: Get fields available for stocked items removals
    question: Which fields are required when removing an item from stock?
  - id: InventoryStockedItemsRemove_QueryUserDefinedFieldDefinitions
    intent: Get user-defined fields for stocked items removals
    question: Which user-defined fields exist on stocked items removals?
  phrasing_ops: 3
  slug: kaseya-inventorystockeditemsremove-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryStockedItemsRemoveChild API from Kaseya — 4 operation(s) for inventorystockeditemsremovechild.
  name: Kaseya Inventory Stocked Items Remove Child API
  phrasing_intents:
  - id: InventoryStockedItemsRemoveChild_CreateEntity
    intent: Remove stocked items from an inventory product
    question: How do I remove stocked items from an inventory product?
  - id: InventoryStockedItemsRemoveChild_QueryEntityInformation
    intent: Get the remove-child form for an inventory product
    question: What fields does the stocked item removal form have for an inventory product?
  - id: InventoryStockedItemsRemoveChild_QueryFieldDefinitions
    intent: List fields of the remove-child form
    question: Which fields does the stocked item removal form accept for an inventory product?
  - id: InventoryStockedItemsRemoveChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of the remove-child form
    question: What user-defined fields does the stocked item removal form have?
  phrasing_ops: 4
  slug: kaseya-inventorystockeditemsremovechild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryStockedItemsTransfer API from Kaseya — 3 operation(s) for inventorystockeditemstransfer.
  name: Kaseya Inventory Stocked Items Transfer API
  phrasing_intents:
  - id: InventoryStockedItemsTransfer_QueryEntityInformation
    intent: Get stocked items transfer entity information
    question: What entity details does the Autotask API expose for inventory stocked items transfers?
  - id: InventoryStockedItemsTransfer_QueryFieldDefinitions
    intent: List standard fields on stocked items transfer
    question: What standard fields make up an inventory stocked items transfer record?
  - id: InventoryStockedItemsTransfer_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on stocked items transfer
    question: What user-defined fields are configured on inventory stocked items transfers?
  phrasing_ops: 3
  slug: kaseya-inventorystockeditemstransfer-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryStockedItemsTransferChild API from Kaseya — 4 operation(s) for inventorystockeditemstransferchild.
  name: Kaseya Inventory Stocked Items Transfer Child API
  phrasing_intents:
  - id: InventoryStockedItemsTransferChild_CreateEntity
    intent: Transfer stocked items between inventory locations
    question: How do I move a quantity of stocked items from one location to another?
  - id: InventoryStockedItemsTransferChild_QueryEntityInformation
    intent: Get transfer child entity information
    question: What fields does the stocked items transfer entity have?
  - id: InventoryStockedItemsTransferChild_QueryFieldDefinitions
    intent: List fields of the stocked items transfer entity
    question: Which fields make up the stocked items transfer entity?
  - id: InventoryStockedItemsTransferChild_QueryUserDefinedFieldDefinitions
    intent: Get UDF definitions for stocked item transfers
    question: What user defined fields can I read on stocked item transfer lines?
  phrasing_ops: 4
  slug: kaseya-inventorystockeditemstransferchild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InventoryTransfers API from Kaseya — 7 operation(s) for inventorytransfers.
  name: Kaseya Inventory Transfers API
  phrasing_intents:
  - id: InventoryTransfers_UrlParameterQuery
    intent: Search inventory transfers by text
    question: How do I search inventory transfers by a keyword?
  - id: InventoryTransfers_Query
    intent: Query inventory transfers with a filter
    question: Can I filter inventory transfers with a JSON filter?
  - id: InventoryTransfers_QueryItem
    intent: Get one inventory transfer
    question: How do I look up a single inventory transfer?
  - id: InventoryTransfers_UrlParameterQueryCount
    intent: Count inventory transfers by text
    question: How many inventory transfers match a keyword?
  - id: InventoryTransfers_QueryCount
    intent: Count inventory transfers using a JSON filter
    question: How many inventory transfers match a JSON filter?
  - id: InventoryTransfers_CreateEntity
    intent: Transfer inventory between locations
    question: How do I move stock from one location to another?
  - id: InventoryTransfers_QueryEntityInformation
    intent: Get inventory transfers entity information
    question: What does the inventory transfers entity include?
  - id: InventoryTransfers_QueryFieldDefinitions
    intent: Get field definitions for inventory transfers
    question: Which fields make up an inventory transfer record?
  phrasing_ops: 9
  slug: kaseya-inventorytransfers-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The InvoiceMarkupApiIntegration API from Kaseya — 3 operation(s) for invoicemarkupapiintegration.
  name: Kaseya Invoice Markup API Integration API
  phrasing_intents:
  - id: InvoiceMarkupApiIntegration_QueryInvoiceMarkupHtml
    intent: Get an invoice's HTML markup
    question: How do I get the HTML markup used to render an invoice?
  - id: InvoiceMarkupApiIntegration_QueryInvoiceMarkupXml
    intent: Get an invoice's XML markup
    question: How do I get the XML invoice template markup?
  - id: InvoiceMarkupApiIntegration_QueryInvoicePdf
    intent: Get an invoice as a PDF
    question: How do I download an invoice as a PDF?
  phrasing_ops: 3
  slug: kaseya-invoicemarkupapiintegration-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Invoices API from Kaseya — 12 operation(s) for invoices.
  name: Kaseya Invoices API
  phrasing_intents:
  - id: Invoices_UrlParameterQuery
    intent: Search invoices with a URL query
    question: How do I find invoices matching a search term using a URL query?
  - id: Invoices_Query
    intent: Search invoices with a POST body
    question: Can I search invoices with a POST body and a filter?
  - id: Invoices_QueryItem
    intent: Get one invoice by ID
    question: How do I fetch a single invoice by its ID?
  - id: Invoices_UrlParameterQueryCount
    intent: Count invoices with a URL query
    question: How many invoices match a search term using a URL query?
  - id: Invoices_QueryCount
    intent: Count invoices with a POST body
    question: Can I count invoices with a POST body and a filter?
  - id: Invoices_UpdateEntity
    intent: Replace an invoice record
    question: How do I overwrite an entire invoice record with new values?
  - id: Invoices_PatchEntity
    intent: Change fields on an invoice
    question: Can I change only the due date or payment term of an invoice?
  - id: Invoices_QueryEntityInformation
    intent: Get the invoices entity's information
    question: What does the invoice entity in Kaseya look like, and what's the account ID on it?
  phrasing_ops: 15
  slug: kaseya-invoices-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The ITG API from Kaseya — 16 operation(s) for itg.
  name: Kaseya ITG API
  phrasing_intents:
  - id: GetITGAccessInfo
    intent: Get IT Glue integration access info
    question: How do I check the access details for my IT Glue integration?
  - id: GetTicketsSync
    intent: List IT Glue tickets synced to Kaseya
    question: Which tickets have been synced from IT Glue to Kaseya recently?
  - id: GetTicketSync
    intent: Get one synced IT Glue ticket
    question: How do I fetch a single ticket that was synced from IT Glue?
  - id: GetTicketGlobalSearch
    intent: Search synced IT Glue tickets
    question: Can I search synced IT Glue tickets by keyword?
  - id: GetITGSuggestedResources
    intent: Get IT Glue suggested resources
    question: What IT Glue resources are suggested for a contact or account?
  - id: GetITGSuggestedResourcesCount
    intent: Count IT Glue suggested resources
    question: How many IT Glue resources are suggested for a contact or account?
  - id: GetITGPasswordValue
    intent: Get an IT Glue password value
    question: How do I retrieve the actual password stored in IT Glue?
  - id: GetItgStatus
    intent: Check the IT Glue integration status
    question: Is my IT Glue integration connected and working?
  phrasing_ops: 18
  slug: kaseya-itg-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The K1AccessControls API from Kaseya — 5 operation(s) for k1accesscontrols.
  name: Kaseya K1 Access Controls API
  phrasing_intents:
  - id: GetK1AccessControlSettings
    intent: Get K1 access control settings
    question: What are the current K1 access control settings?
  - id: PutK1AccessControlSettings
    intent: Update K1 access control settings
    question: How do I turn K1 access control on or off?
  - id: PostK1AccessControlSettings
    intent: Create K1 access control settings
    question: Can I create a new K1 access control configuration?
  - id: GetK1AccessControlMappings
    intent: List K1 access control mappings
    question: Which access groups are mapped to security roles in K1 access control?
  - id: PostK1AccessControlMapping
    intent: Map an access group to security roles
    question: How do I give a security role access to an access group?
  - id: GetK1AccessControlAccessGroups
    intent: List K1 access groups
    question: What access groups are defined for K1 access control?
  - id: PutK1AccessControlMapping
    intent: Update an access control mapping
    question: Can I change the security roles on an existing access control mapping?
  - id: DeleteK1AccessControlMapping
    intent: Delete an access control mapping
    question: How do I remove an access group from security role mappings?
  phrasing_ops: 9
  slug: kaseya-k1accesscontrols-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The K1CentralizedConfiguration API from Kaseya — 1 operation(s) for k1centralizedconfiguration.
  name: Kaseya K1 Centralized Configuration API
  phrasing_intents:
  - id: PostK1CentralizedConfigurations
    intent: Send a K1 centralized configuration notification
    question: How do I send a centralized configuration notification to K1?
  phrasing_ops: 1
  slug: kaseya-k1centralizedconfiguration-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The K1CooperBots API from Kaseya — 8 operation(s) for k1cooperbots.
  name: Kaseya K1 Cooper Bots API
  phrasing_intents:
  - id: GetWorkTypesLookup
    intent: Search work types
    question: Which work types can I assign to tickets?
  - id: GetWorkTypeLookup
    intent: Get a work type
    question: What are the details of one work type?
  - id: GetK1ResourcesLookup
    intent: Search resources
    question: Which resources are available for work assignment?
  - id: GetK1ResourceLookup
    intent: Get a resource
    question: What are the details of one resource?
  - id: GetK1RolesLookup
    intent: Search roles
    question: Which roles can I assign to resources?
  - id: GetK1RoleLookup
    intent: Get a role
    question: What are the details of one role?
  - id: GetK1TicketStatusesLookup
    intent: Search ticket statuses
    question: Which statuses can a ticket have?
  - id: getV2KaseyaOneTicketsStatusesLookupById
    intent: Get a ticket status
    question: What are the details of one ticket status?
  phrasing_ops: 8
  slug: kaseya-k1cooperbots-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The K1Gorgon API from Kaseya — 1 operation(s) for k1gorgon.
  name: Kaseya K1 Gorgon API
  phrasing_intents:
  - id: PostK1GorgonProvisioningNotifications
    intent: Notify of Kaseya One provisioning events
    question: How do I send provisioning events to Kaseya One?
  phrasing_ops: 1
  slug: kaseya-k1gorgon-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The K1IntegratedCustomerBilling API from Kaseya — 4 operation(s) for k1integratedcustomerbilling.
  name: Kaseya K1 Integrated Customer Billing API
  phrasing_intents:
  - id: GetK1SSOModules
    intent: List K1 Single Sign-On modules
    question: Which K1 Single Sign-On modules are configured?
  - id: GetK1Status
    intent: Check the K1 integration status
    question: Is the K1 integration up and running?
  - id: GetK1ProductOrganizationMappings
    intent: Get K1 product-to-organization mappings
    question: Which K1 product is mapped to a given organization?
  - id: PostK1ProductOrganizationMappings
    intent: Map K1 products to organizations
    question: How do I map a K1 product to an organization?
  - id: SearchK1ProductOrganizationMappings
    intent: Search K1 product-to-organization mappings
    question: Can I search K1 product-to-organization mappings with a filter?
  phrasing_ops: 5
  slug: kaseya-k1integratedcustomerbilling-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The K1TicketAction API from Kaseya — 1 operation(s) for k1ticketaction.
  name: Kaseya K1 Ticket Action API
  phrasing_intents:
  - id: PostK1TicketActionNotifications
    intent: Send a K1 ticket action notification
    question: How do I send a notification about a K1 ticket action?
  phrasing_ops: 1
  slug: kaseya-k1ticketaction-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The K1User API from Kaseya — 2 operation(s) for k1user.
  name: Kaseya K1 User API
  phrasing_intents:
  - id: K1GetUsersList
    intent: Search Kaseya One users
    question: How do I find a user in Kaseya One by name?
  - id: PostK1UserDeprovisioningNotifications
    intent: Send K1 user deprovisioning notifications
    question: How do I notify Kaseya One when a user is deprovisioned?
  phrasing_ops: 2
  slug: kaseya-k1user-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The KnowledgeBaseArticlesChild API from Kaseya — 5 operation(s) for knowledgebasearticleschild.
  name: Kaseya Knowledge Base Articles Child API
  phrasing_intents:
  - id: KnowledgeBaseArticlesChild_Query
    intent: List knowledge base articles in a category
    question: What knowledge base articles are in a given category?
  - id: KnowledgeBaseArticlesChild_UpdateEntity
    intent: Replace a knowledge base article
    question: How do I overwrite an existing knowledge base article with new content?
  - id: KnowledgeBaseArticlesChild_CreateEntity
    intent: Add a knowledge base article to a category
    question: How do I add a new knowledge base article to a category?
  - id: KnowledgeBaseArticlesChild_PatchEntity
    intent: Update fields of a knowledge base article
    question: Can I change just the keywords or publish status of a knowledge base article?
  - id: KnowledgeBaseArticlesChild_QueryItem
    intent: Get one knowledge base article
    question: What title and keywords does a specific knowledge base article have?
  - id: KnowledgeBaseArticlesChild_DeleteEntity
    intent: Delete a knowledge base article
    question: How do I remove a knowledge base article from a category?
  - id: KnowledgeBaseArticlesChild_QueryEntityInformation
    intent: Get knowledge base article entity info
    question: What are the entity information fields for knowledge base articles?
  - id: KnowledgeBaseArticlesChild_QueryFieldDefinitions
    intent: List knowledge base article fields
    question: Which fields make up a knowledge base article record?
  phrasing_ops: 9
  slug: kaseya-knowledgebasearticleschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Listing API from Kaseya — 3 operation(s) for listing.
  name: Kaseya Listing API
  phrasing_intents:
  - id: GetListingSearchColumns
    intent: List the search columns for a module
    question: Which fields can I search on for a given module?
  - id: GetSearchComboItems
    intent: List the values for a search column
    question: What values can I pick for a search column?
  - id: GetListingColumns
    intent: List the columns of a listing module
    question: Which columns are shown in a listing for a module?
  phrasing_ops: 3
  slug: kaseya-listing-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Locations API from Kaseya — 1 operation(s) for locations.
  name: Kaseya Locations API
  phrasing_intents:
  - id: GetLocationsLookup
    intent: Look up locations
    question: How do I find the location IDs for my sites?
  phrasing_ops: 1
  slug: kaseya-locations-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Lookups API from Kaseya — 1 operation(s) for lookups.
  name: Kaseya Lookups API
  phrasing_intents:
  - id: GetLookups
    intent: Get a lookup table
    question: What values does a lookup table contain?
  phrasing_ops: 1
  slug: kaseya-lookups-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The MetadataApiIntegration API from Kaseya — 1 operation(s) for metadataapiintegration.
  name: Kaseya Metadata API Integration API
  phrasing_intents:
  - id: MetadataApiIntegration_QueryEntityInformation
    intent: Get entity information for the metadata API integration
    question: What does the metadata API integration return about each entity?
  phrasing_ops: 1
  slug: kaseya-metadataapiintegration-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ModuleAccessApiIntegration API from Kaseya — 1 operation(s) for moduleaccessapiintegration.
  name: Kaseya Module Access API Integration API
  phrasing_intents:
  - id: ModuleAccessApiIntegration_QueryModuleAccess
    intent: Check which modules a user has access to
    question: Which modules can the current user access through the module access API?
  phrasing_ops: 1
  slug: kaseya-moduleaccessapiintegration-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The MyTickets API from Kaseya — 3 operation(s) for mytickets.
  name: Kaseya My Tickets API
  phrasing_intents:
  - id: GetMyTickets
    intent: List my service desk tickets
    question: Which tickets have I opened in the service desk?
  - id: SearchMyTickets
    intent: Search my service desk tickets
    question: How do I search my tickets with a complex filter?
  - id: SearchClientPortalMyTickets
    intent: Search my client portal tickets
    question: How do I search tickets from the client portal?
  phrasing_ops: 3
  slug: kaseya-mytickets-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Opportunities API from Kaseya — 12 operation(s) for opportunities.
  name: Kaseya Opportunities API
  phrasing_intents:
  - id: Opportunities_UrlParameterQuery
    intent: Search opportunities with a GET query
    question: How do I find opportunities matching a search term with a simple GET request?
  - id: Opportunities_Query
    intent: Search opportunities with a POST body
    question: Can I send a complex opportunity search in a POST body?
  - id: Opportunities_QueryItem
    intent: Get one opportunity
    question: How do I look up a single opportunity by ID?
  - id: Opportunities_UrlParameterQueryCount
    intent: Count opportunities with a GET query
    question: How many opportunities match a search term with a GET query?
  - id: Opportunities_QueryCount
    intent: Count opportunities with a POST body
    question: Can I count opportunities with a complex filter in a POST body?
  - id: Opportunities_UpdateEntity
    intent: Update an opportunity
    question: Can I change the projected close date of an existing opportunity?
  - id: Opportunities_CreateEntity
    intent: Create an opportunity
    question: How do I create a new opportunity?
  - id: Opportunities_PatchEntity
    intent: Update selected fields of an opportunity
    question: Can I change just the probability or next step of an opportunity?
  phrasing_ops: 19
  slug: kaseya-opportunities-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The OpportunityAttachments API from Kaseya — 5 operation(s) for opportunityattachments.
  name: Kaseya Opportunity Attachments API
  phrasing_intents:
  - id: OpportunityAttachments_QueryEntityInformation
    intent: Get opportunity attachments entity metadata
    question: Which objects are attachments on opportunities?
  - id: OpportunityAttachments_QueryFieldDefinitions
    intent: Get opportunity attachment field definitions
    question: Which fields can I filter opportunity attachments on?
  - id: OpportunityAttachments_UrlParameterQuery
    intent: Search opportunity attachments by URL
    question: How do I search opportunity attachments by a keyword in the URL?
  - id: OpportunityAttachments_Query
    intent: Query opportunity attachments
    question: Can I filter opportunity attachments with a POST query?
  - id: OpportunityAttachments_QueryItem
    intent: Get an opportunity attachment
    question: How do I look up one opportunity attachment by ID?
  - id: OpportunityAttachments_UrlParameterQueryCount
    intent: Count opportunity attachments by URL
    question: How many opportunity attachments match a keyword in the URL?
  - id: OpportunityAttachments_QueryCount
    intent: Count opportunity attachments
    question: How many attachments are on opportunities?
  phrasing_ops: 7
  slug: kaseya-opportunityattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The OpportunityAttachmentsChild API from Kaseya — 2 operation(s) for opportunityattachmentschild.
  name: Kaseya Opportunity Attachments Child API
  phrasing_intents:
  - id: OpportunityAttachmentsChild_Query
    intent: List attachments on an opportunity
    question: What files are attached to a sales opportunity?
  - id: OpportunityAttachmentsChild_CreateEntity
    intent: Attach a file to an opportunity
    question: How do I attach a proposal PDF to a sales opportunity?
  - id: OpportunityAttachmentsChild_QueryItem
    intent: Get one opportunity attachment
    question: What type and size is a specific file attached to an opportunity?
  - id: OpportunityAttachmentsChild_DeleteEntity
    intent: Remove an attachment from an opportunity
    question: How do I remove a file from a sales opportunity?
  phrasing_ops: 4
  slug: kaseya-opportunityattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The OpportunityCategories API from Kaseya — 7 operation(s) for opportunitycategories.
  name: Kaseya Opportunity Categories API
  phrasing_intents:
  - id: OpportunityCategories_UrlParameterQuery
    intent: Search opportunity categories by name
    question: How do I find opportunity categories whose name matches a keyword?
  - id: OpportunityCategories_Query
    intent: Search opportunity categories with a POST body
    question: Can I filter opportunity categories with a POST body and a filter expression?
  - id: OpportunityCategories_QueryItem
    intent: Get one opportunity category
    question: What color and nickname does a specific opportunity category have?
  - id: OpportunityCategories_UrlParameterQueryCount
    intent: Count opportunity categories by name
    question: How many opportunity categories match a keyword?
  - id: OpportunityCategories_QueryCount
    intent: Count opportunity categories with a filter body
    question: Is there a POST count endpoint for opportunity categories that accepts a filter body?
  - id: OpportunityCategories_UpdateEntity
    intent: Replace an opportunity category
    question: How do I rename an opportunity category or change its color?
  - id: OpportunityCategories_PatchEntity
    intent: Change an opportunity category
    question: Can I change just the nickname of an opportunity category?
  - id: OpportunityCategories_QueryEntityInformation
    intent: Get opportunity categories entity information
    question: What are the basic entity details for the opportunity categories record type?
  phrasing_ops: 10
  slug: kaseya-opportunitycategories-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The OrganizationalLevel1 API from Kaseya — 7 operation(s) for organizationallevel1.
  name: Kaseya Organizational Level1 API
  phrasing_intents:
  - id: OrganizationalLevel1_UrlParameterQuery
    intent: Search organizational levels by name
    question: How do I find an organizational level by its name?
  - id: OrganizationalLevel1_Query
    intent: Query organizational levels with a filter
    question: Can I filter organizational levels with a POST body?
  - id: OrganizationalLevel1_QueryItem
    intent: Get one organizational level
    question: How do I look up a single organizational level by ID?
  - id: OrganizationalLevel1_UrlParameterQueryCount
    intent: Count organizational levels by name
    question: How many organizational levels match a name?
  - id: OrganizationalLevel1_QueryCount
    intent: Count organizational levels with a filter
    question: How many organizational levels match a filter I define in a request body?
  - id: OrganizationalLevel1_UpdateEntity
    intent: Replace an organizational level
    question: How do I rename or deactivate an organizational level?
  - id: OrganizationalLevel1_CreateEntity
    intent: Create an organizational level
    question: How do I add a new organizational level?
  - id: OrganizationalLevel1_PatchEntity
    intent: Rename or deactivate an organizational level
    question: Can I rename an organizational level by its ID?
  phrasing_ops: 11
  slug: kaseya-organizationallevel1-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The OrganizationalLevel2 API from Kaseya — 7 operation(s) for organizationallevel2.
  name: Kaseya Organizational Level2 API
  phrasing_intents:
  - id: OrganizationalLevel2_UrlParameterQuery
    intent: Search organizational level 2 records by name
    question: How do I find an organizational level 2 record by its name?
  - id: OrganizationalLevel2_Query
    intent: Search organizational level 2 records with a POST body
    question: Can I filter organizational level 2 records with a POST body search?
  - id: OrganizationalLevel2_QueryItem
    intent: Get one organizational level 2 record
    question: How do I look up a single organizational level 2 record by ID?
  - id: OrganizationalLevel2_UrlParameterQueryCount
    intent: Count organizational level 2 records by name
    question: How many organizational level 2 records match a name?
  - id: OrganizationalLevel2_QueryCount
    intent: Count organizational level 2 records
    question: How many organizational level 2 records are set up?
  - id: OrganizationalLevel2_UpdateEntity
    intent: Replace an organizational level 2 record
    question: How do I fully replace an organizational level 2 record?
  - id: OrganizationalLevel2_CreateEntity
    intent: Create an organizational level 2 record
    question: How do I add a new organizational level 2 record?
  - id: OrganizationalLevel2_PatchEntity
    intent: Update an organizational level 2 record
    question: Can I rename an organizational level 2 record?
  phrasing_ops: 11
  slug: kaseya-organizationallevel2-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The OrganizationalLevelAssociation API from Kaseya — 7 operation(s) for organizationallevelassociation.
  name: Kaseya Organizational Level Association API
  phrasing_intents:
  - id: OrganizationalLevelAssociation_UrlParameterQuery
    intent: Search organizational level associations by name
    question: How do I find the organizational level associations that match a name?
  - id: OrganizationalLevelAssociation_Query
    intent: Query organizational level associations with a filter
    question: How do I filter organizational level associations?
  - id: OrganizationalLevelAssociation_QueryItem
    intent: Get one organizational level association
    question: How do I look up a single organizational level association?
  - id: OrganizationalLevelAssociation_UrlParameterQueryCount
    intent: Count organizational level associations by name
    question: How many organizational level associations match a name?
  - id: OrganizationalLevelAssociation_QueryCount
    intent: Count organizational level associations by filter
    question: How many organizational level associations satisfy my filter?
  - id: OrganizationalLevelAssociation_UpdateEntity
    intent: Update an organizational level association
    question: How do I deactivate an organizational level association?
  - id: OrganizationalLevelAssociation_CreateEntity
    intent: Create an organizational level association
    question: How do I link one organizational level to another?
  - id: OrganizationalLevelAssociation_PatchEntity
    intent: Patch part of an organizational level association
    question: Can I change just one field on an association without resending the whole record?
  phrasing_ops: 11
  slug: kaseya-organizationallevelassociation-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The OrganizationalResources API from Kaseya — 6 operation(s) for organizationalresources.
  name: Kaseya Organizational Resources API
  phrasing_intents:
  - id: OrganizationalResources_UrlParameterQuery
    intent: Search organizational resources by name
    question: How do I find organizational resources by a name like a company or contact?
  - id: OrganizationalResources_Query
    intent: Search organizational resources with a POST body
    question: Can I filter organizational resources with a POST body and a filter expression?
  - id: OrganizationalResources_QueryItem
    intent: Get one organizational resource
    question: How do I look up a single organizational resource by its ID?
  - id: OrganizationalResources_UrlParameterQueryCount
    intent: Count organizational resources by name
    question: How many organizational resources match a given name?
  - id: OrganizationalResources_QueryCount
    intent: Count organizational resources using a POST filter
    question: How many organizational resources does my filter body match?
  - id: OrganizationalResources_QueryEntityInformation
    intent: Get organizational resources entity information
    question: What does the organizational resources entity support?
  - id: OrganizationalResources_QueryFieldDefinitions
    intent: List organizational resource field definitions
    question: What standard fields are defined on organizational resources?
  - id: OrganizationalResources_QueryUserDefinedFieldDefinitions
    intent: List user-defined organizational resource fields
    question: Which user-defined fields are on organizational resources?
  phrasing_ops: 8
  slug: kaseya-organizationalresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The OrganizationalResourcesChild API from Kaseya — 5 operation(s) for organizationalresourceschild.
  name: Kaseya Organizational Resources Child API
  phrasing_intents:
  - id: OrganizationalResourcesChild_Query
    intent: List resources under an organizational level
    question: What resources sit under a given organizational level?
  - id: OrganizationalResourcesChild_QueryItem
    intent: Get one resource under an organizational level
    question: How do I fetch a single resource under an organizational level?
  - id: OrganizationalResourcesChild_QueryEntityInformation
    intent: Get entity information for an organizational level
    question: What entity information is available for an organizational level?
  - id: OrganizationalResourcesChild_QueryFieldDefinitions
    intent: List field definitions for an organizational level
    question: Which fields are defined for an organizational level?
  - id: OrganizationalResourcesChild_QueryUserDefinedFieldDefinitions
    intent: Get user-defined field definitions for an organization
    question: What custom fields are defined for a given organizational resource?
  phrasing_ops: 5
  slug: kaseya-organizationalresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Phases API from Kaseya — 6 operation(s) for phases.
  name: Kaseya Phases API
  phrasing_intents:
  - id: Phases_UrlParameterQuery
    intent: Search phases by name
    question: How do I find a phase by its name?
  - id: Phases_Query
    intent: Search phases with a POST body
    question: Can I search phases with a filter in a POST body?
  - id: Phases_QueryItem
    intent: Get a phase by ID
    question: How do I look up one phase by its ID?
  - id: Phases_UrlParameterQueryCount
    intent: Count phases matching a name
    question: How many phases match a given name?
  - id: Phases_QueryCount
    intent: Count phases matching a POST filter
    question: How many phases satisfy a filter I send in a POST body?
  - id: Phases_QueryEntityInformation
    intent: Get phases entity information
    question: What general information does the phases entity expose?
  - id: Phases_QueryFieldDefinitions
    intent: List phases field definitions
    question: Which standard fields does a phase have?
  - id: Phases_QueryUserDefinedFieldDefinitions
    intent: List phases user-defined field definitions
    question: What custom fields have been defined on phases?
  phrasing_ops: 8
  slug: kaseya-phases-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PhasesChild API from Kaseya — 5 operation(s) for phaseschild.
  name: Kaseya Phases Child API
  phrasing_intents:
  - id: PhasesChild_Query
    intent: List phases of a project
    question: What phases are defined under a project?
  - id: PhasesChild_UpdateEntity
    intent: Replace a phase's details
    question: How do I overwrite a phase's estimated hours and due date?
  - id: PhasesChild_CreateEntity
    intent: Add a phase to a project
    question: How do I add a new phase to a project?
  - id: PhasesChild_PatchEntity
    intent: Change a phase's details
    question: How do I move a phase's due date without replacing it?
  - id: PhasesChild_QueryItem
    intent: Get one phase of a project
    question: What are the details of a specific phase in a project?
  - id: PhasesChild_QueryEntityInformation
    intent: Get phase entity information
    question: What fields does a phase record have?
  - id: PhasesChild_QueryFieldDefinitions
    intent: List phase field definitions
    question: Which fields can a phase record contain?
  - id: PhasesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined phase fields
    question: What user-defined fields exist on project phases?
  phrasing_ops: 8
  slug: kaseya-phaseschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The PO API from Kaseya — 1 operation(s) for po.
  name: Kaseya PO API
  phrasing_intents:
  - id: GetPOLookups
    intent: Look up purchase order numbers
    question: How do I find a purchase order number for a vendor item?
  phrasing_ops: 1
  slug: kaseya-po-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PriceListMaterialCodes API from Kaseya — 7 operation(s) for pricelistmaterialcodes.
  name: Kaseya Price List Material Codes API
  phrasing_intents:
  - id: PriceListMaterialCodes_UrlParameterQuery
    intent: Search price list material codes by text
    question: How do I find material codes on a price list by a keyword?
  - id: PriceListMaterialCodes_Query
    intent: Search price list material codes with a filter
    question: Can I filter price list material codes by a condition?
  - id: PriceListMaterialCodes_QueryItem
    intent: Get one price list material code
    question: How do I look up a single material code on a price list?
  - id: PriceListMaterialCodes_UrlParameterQueryCount
    intent: Count price list material codes by text
    question: How many material codes on a price list match a keyword?
  - id: PriceListMaterialCodes_QueryCount
    intent: Count price list material codes by filter
    question: How many material codes are on my price lists in total?
  - id: PriceListMaterialCodes_UpdateEntity
    intent: Replace a price list material code
    question: How do I overwrite a material code's unit price on a price list?
  - id: PriceListMaterialCodes_PatchEntity
    intent: Change a price list material code
    question: Can I change just the unit price of a material code on a price list?
  - id: PriceListMaterialCodes_QueryEntityInformation
    intent: Get price list material code entity information
    question: What does the price list material code entity support in Autotask?
  phrasing_ops: 10
  slug: kaseya-pricelistmaterialcodes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PriceListProducts API from Kaseya — 7 operation(s) for pricelistproducts.
  name: Kaseya Price List Products API
  phrasing_intents:
  - id: PriceListProducts_UrlParameterQuery
    intent: Search price list products by name
    question: How do I find a product in the price list by its name?
  - id: PriceListProducts_Query
    intent: Query price list products with a filter
    question: Can I filter price list products by a condition and page through the results?
  - id: PriceListProducts_QueryItem
    intent: Get one price list product
    question: How do I look up a single product's price and currency?
  - id: PriceListProducts_UrlParameterQueryCount
    intent: Count price list products by name
    question: How many products in the price list match a search term?
  - id: PriceListProducts_QueryCount
    intent: Count price list products by filter
    question: How many price list products satisfy a filter condition I define?
  - id: PriceListProducts_UpdateEntity
    intent: Replace a price list product's price
    question: How do I set a new unit price for a product in the price list?
  - id: PriceListProducts_PatchEntity
    intent: Change a price list product's price
    question: Can I change just the unit price of a price list product?
  - id: PriceListProducts_QueryEntityInformation
    intent: Get price list product entity information
    question: What does the API say about the price list product entity overall?
  phrasing_ops: 10
  slug: kaseya-pricelistproducts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PriceListProductTiers API from Kaseya — 7 operation(s) for pricelistproducttiers.
  name: Kaseya Price List Product Tiers API
  phrasing_intents:
  - id: PriceListProductTiers_UrlParameterQuery
    intent: Search price list product tiers by name
    question: How do I find price list product tiers whose name matches a string?
  - id: PriceListProductTiers_Query
    intent: Search price list product tiers with a filter
    question: Can I filter price list product tiers with a POST body filter?
  - id: PriceListProductTiers_QueryItem
    intent: Get one price list product tier
    question: How do I look up a single product tier by its ID?
  - id: PriceListProductTiers_UrlParameterQueryCount
    intent: Count price list product tiers by name
    question: How many product tiers match a name search?
  - id: PriceListProductTiers_QueryCount
    intent: Count price list product tiers matching a filter
    question: How many product tiers match a filter?
  - id: PriceListProductTiers_UpdateEntity
    intent: Replace a product tier's price
    question: How do I set the unit price of a product tier?
  - id: PriceListProductTiers_PatchEntity
    intent: Change a product tier's price
    question: Can I change just the unit price of a product tier?
  - id: PriceListProductTiers_QueryEntityInformation
    intent: Get the price list product tier entity
    question: What entity type are price list product tiers?
  phrasing_ops: 10
  slug: kaseya-pricelistproducttiers-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PriceListRoles API from Kaseya — 7 operation(s) for pricelistroles.
  name: Kaseya Price List Roles API
  phrasing_intents:
  - id: PriceListRoles_UrlParameterQuery
    intent: Search price list roles by keyword
    question: How do I find price list roles by a keyword?
  - id: PriceListRoles_Query
    intent: Query price list roles with a filter
    question: Can I filter price list roles with a query body?
  - id: PriceListRoles_QueryItem
    intent: Get one price list role
    question: How do I look up a single price list role by ID?
  - id: PriceListRoles_UrlParameterQueryCount
    intent: Count price list roles matching a keyword
    question: How many price list roles match a keyword?
  - id: PriceListRoles_QueryCount
    intent: Count price list roles using a query body
    question: How many price list roles does a JSON query body filter match?
  - id: PriceListRoles_UpdateEntity
    intent: Replace a price list role
    question: How do I overwrite a price list role's hourly rate?
  - id: PriceListRoles_PatchEntity
    intent: Change a price list role's hourly rate
    question: Can I change just the hourly rate of a price list role?
  - id: PriceListRoles_QueryEntityInformation
    intent: Get price list roles entity info
    question: What fields are on a price list role?
  phrasing_ops: 10
  slug: kaseya-pricelistroles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PriceListServiceBundles API from Kaseya — 7 operation(s) for pricelistservicebundles.
  name: Kaseya Price List Service Bundles API
  phrasing_intents:
  - id: PriceListServiceBundles_UrlParameterQuery
    intent: Search price list service bundles by name
    question: How do I find service bundles in a price list by name?
  - id: PriceListServiceBundles_Query
    intent: Search price list service bundles with a filter
    question: Can I filter price list service bundles by a condition?
  - id: PriceListServiceBundles_QueryItem
    intent: Get one price list service bundle
    question: How do I look up a single service bundle in a price list?
  - id: PriceListServiceBundles_UrlParameterQueryCount
    intent: Count price list service bundles by name
    question: How many service bundles match a search term in a price list?
  - id: PriceListServiceBundles_QueryCount
    intent: Count price list service bundles
    question: How many service bundles are in a price list?
  - id: PriceListServiceBundles_UpdateEntity
    intent: Replace a price list service bundle
    question: How do I overwrite a service bundle's unit price in a price list?
  - id: PriceListServiceBundles_PatchEntity
    intent: Change a price list service bundle
    question: Can I change just the unit price of a service bundle in a price list?
  - id: PriceListServiceBundles_QueryEntityInformation
    intent: Describe the service bundles entity
    question: What is the full schema of the price list service bundles entity?
  phrasing_ops: 10
  slug: kaseya-pricelistservicebundles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PriceListServices API from Kaseya — 7 operation(s) for pricelistservices.
  name: Kaseya Price List Services API
  phrasing_intents:
  - id: PriceListServices_UrlParameterQuery
    intent: Search price list services by name
    question: How do I find a service in the price list by its name?
  - id: PriceListServices_Query
    intent: Query price list services with a filter
    question: Can I filter price list services by a condition?
  - id: PriceListServices_QueryItem
    intent: Get one price list service
    question: How do I look up a single service in the price list?
  - id: PriceListServices_UrlParameterQueryCount
    intent: Count price list services by name
    question: How many services in the price list match a name?
  - id: PriceListServices_QueryCount
    intent: Count price list services matching a filter
    question: How many price list services match a filter?
  - id: PriceListServices_UpdateEntity
    intent: Replace a price list service
    question: How do I overwrite a price list service's unit price?
  - id: PriceListServices_PatchEntity
    intent: Change a price list service's unit price
    question: Can I change just the unit price of a price list service?
  - id: PriceListServices_QueryEntityInformation
    intent: List price list entity information
    question: What price list records and fields exist in Autotask PSA?
  phrasing_ops: 10
  slug: kaseya-pricelistservices-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PriceListWorkTypeModifiers API from Kaseya — 7 operation(s) for pricelistworktypemodifiers.
  name: Kaseya Price List Work Type Modifiers API
  phrasing_intents:
  - id: PriceListWorkTypeModifiers_UrlParameterQuery
    intent: Search price list work type modifiers by text
    question: How do I find work type modifiers on a price list by keyword?
  - id: PriceListWorkTypeModifiers_Query
    intent: Query price list work type modifiers with a body filter
    question: Can I filter price list work type modifiers with a JSON body filter?
  - id: PriceListWorkTypeModifiers_QueryItem
    intent: Get one price list work type modifier
    question: How do I look up a single work type modifier on a price list?
  - id: PriceListWorkTypeModifiers_UrlParameterQueryCount
    intent: Count price list work type modifiers by text
    question: How many work type modifiers on price lists match a keyword?
  - id: PriceListWorkTypeModifiers_QueryCount
    intent: Count work type modifiers using a JSON filter
    question: How many price list work type modifiers does a JSON body filter select?
  - id: PriceListWorkTypeModifiers_UpdateEntity
    intent: Replace a price list work type modifier
    question: How do I overwrite a work type modifier on a price list?
  - id: PriceListWorkTypeModifiers_PatchEntity
    intent: Change a price list work type modifier
    question: Can I change just the value of a work type modifier on a price list?
  - id: PriceListWorkTypeModifiers_QueryEntityInformation
    intent: Get price list work type modifier entity info
    question: What does the entity information for price list work type modifiers describe?
  phrasing_ops: 10
  slug: kaseya-pricelistworktypemodifiers-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Priorities API from Kaseya — 1 operation(s) for priorities.
  name: Kaseya Priorities API
  phrasing_intents:
  - id: GetPriorityLookups
    intent: Get priority lookup values
    question: What priority values can I use for tickets?
  phrasing_ops: 1
  slug: kaseya-priorities-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProductNotes API from Kaseya — 6 operation(s) for productnotes.
  name: Kaseya Product Notes API
  phrasing_intents:
  - id: ProductNotes_UrlParameterQuery
    intent: Search product notes by keyword
    question: How do I search product notes for a keyword using query parameters?
  - id: ProductNotes_Query
    intent: Search product notes with a POST body
    question: Can I search product notes with a filter in a POST body?
  - id: ProductNotes_QueryItem
    intent: Get a product note by ID
    question: How do I look up one product note by its ID?
  - id: ProductNotes_UrlParameterQueryCount
    intent: Count product notes matching a keyword
    question: How many product notes mention a given keyword?
  - id: ProductNotes_QueryCount
    intent: Count product notes via the V1.0 API
    question: How do I count product notes using the V1.0 product notes endpoint?
  - id: ProductNotes_QueryEntityInformation
    intent: Get product notes entity information
    question: Which fields and settings does the product notes entity have?
  - id: ProductNotes_QueryFieldDefinitions
    intent: List product notes field definitions
    question: What are the standard fields on product notes?
  - id: ProductNotes_QueryUserDefinedFieldDefinitions
    intent: List product notes user defined fields
    question: Which user defined fields exist on product notes?
  phrasing_ops: 8
  slug: kaseya-productnotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProductNotesChild API from Kaseya — 5 operation(s) for productnoteschild.
  name: Kaseya Product Notes Child API
  phrasing_intents:
  - id: ProductNotesChild_Query
    intent: List notes on a product
    question: What notes are attached to a product?
  - id: ProductNotesChild_UpdateEntity
    intent: Replace a product note
    question: How do I overwrite a product note with a new title and description?
  - id: ProductNotesChild_CreateEntity
    intent: Add a note to a product
    question: How do I add a note to a product?
  - id: ProductNotesChild_PatchEntity
    intent: Edit a product note
    question: How do I change just the title of a product note?
  - id: ProductNotesChild_QueryItem
    intent: Get one product note
    question: What title and description does a specific product note have?
  - id: ProductNotesChild_QueryEntityInformation
    intent: Get product notes metadata
    question: What metadata does the product notes entity have?
  - id: ProductNotesChild_QueryFieldDefinitions
    intent: List product notes fields
    question: Which fields make up a product note?
  - id: ProductNotesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on product notes
    question: Which user-defined fields are on product notes?
  phrasing_ops: 8
  slug: kaseya-productnoteschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The ProductQuotations API from Kaseya — 2 operation(s) for productquotations.
  name: Kaseya Product Quotations API
  phrasing_intents:
  - id: GetProductQuotationsListSummary
    intent: List product quotations
    question: Which product quotations have been sent to a customer?
  - id: GetProductQuotation
    intent: Get a product quotation
    question: What are the line items on a product quotation?
  phrasing_ops: 2
  slug: kaseya-productquotations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Products API from Kaseya — 15 operation(s) for products.
  name: Kaseya Products API
  phrasing_intents:
  - id: Products_UrlParameterQuery
    intent: Search products by keyword
    question: How do I find products by name with a simple URL query?
  - id: Products_Query
    intent: Query products with a POST body
    question: Can I query products with a JSON body instead of URL parameters?
  - id: Products_QueryItem
    intent: Get a product by ID
    question: How do I look up one product by its ID?
  - id: Products_UrlParameterQueryCount
    intent: Count products matching a keyword
    question: How many products match a keyword?
  - id: Products_QueryCount
    intent: Count products with a POST body
    question: Can I count products using a JSON body instead of URL parameters?
  - id: Products_UpdateEntity
    intent: Update a product
    question: How do I change a product's price or SKU?
  - id: Products_CreateEntity
    intent: Create a product
    question: How do I add a new product with a SKU and price?
  - id: Products_PatchEntity
    intent: Patch a product
    question: Can I change just a product's description or markup rate?
  phrasing_ops: 19
  slug: kaseya-products-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProductTiers API from Kaseya — 6 operation(s) for producttiers.
  name: Kaseya Product Tiers API
  phrasing_intents:
  - id: ProductTiers_UrlParameterQuery
    intent: Search product tiers by name
    question: How do I find a product tier by its name?
  - id: ProductTiers_Query
    intent: Query product tiers with a filter
    question: Can I filter product tiers and include only certain fields?
  - id: ProductTiers_QueryItem
    intent: Get a product tier by ID
    question: How do I look up one product tier by its ID?
  - id: ProductTiers_UrlParameterQueryCount
    intent: Count product tiers matching a name
    question: How many product tiers match a given name?
  - id: ProductTiers_QueryCount
    intent: Count product tiers matching a filter
    question: How many product tiers are configured in Autotask?
  - id: ProductTiers_QueryEntityInformation
    intent: Get product tiers entity information
    question: What does the product tiers entity support according to its metadata?
  - id: ProductTiers_QueryFieldDefinitions
    intent: List product tiers field definitions
    question: What standard fields make up a product tier?
  - id: ProductTiers_QueryUserDefinedFieldDefinitions
    intent: List product tiers user-defined fields
    question: Which custom fields are defined on product tiers?
  phrasing_ops: 8
  slug: kaseya-producttiers-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProductTiersChild API from Kaseya — 5 operation(s) for producttierschild.
  name: Kaseya Product Tiers Child API
  phrasing_intents:
  - id: ProductTiersChild_Query
    intent: List price tiers for a product
    question: What price tiers are defined for a product?
  - id: ProductTiersChild_UpdateEntity
    intent: Replace a product tier
    question: How do I overwrite a price tier on a product?
  - id: ProductTiersChild_CreateEntity
    intent: Add a price tier to a product
    question: How do I add a new tiered price level to a product?
  - id: ProductTiersChild_PatchEntity
    intent: Change a product tier
    question: Can I change just the unit cost of a product tier without resending everything?
  - id: ProductTiersChild_QueryItem
    intent: Get one product tier
    question: What unit price and cost does a specific tier of a product have?
  - id: ProductTiersChild_DeleteEntity
    intent: Delete a product tier
    question: How do I remove a tier from a product?
  - id: ProductTiersChild_QueryEntityInformation
    intent: Get product tier metadata
    question: What metadata is available for the product tiers entity?
  - id: ProductTiersChild_QueryFieldDefinitions
    intent: List product tier fields
    question: Which fields can I set on a product tier?
  phrasing_ops: 9
  slug: kaseya-producttierschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProductVendors API from Kaseya — 6 operation(s) for productvendors.
  name: Kaseya Product Vendors API
  phrasing_intents:
  - id: ProductVendors_UrlParameterQuery
    intent: Search product vendors by name
    question: How do I find product vendors whose name contains a word?
  - id: ProductVendors_Query
    intent: Search product vendors with a POST body
    question: Can I filter product vendors with a POST body search?
  - id: ProductVendors_QueryItem
    intent: Get a product vendor
    question: How do I look up one product vendor by ID?
  - id: ProductVendors_UrlParameterQueryCount
    intent: Count product vendors matching a name
    question: How many product vendors match a search term?
  - id: ProductVendors_QueryCount
    intent: Count product vendors matching a filter body
    question: What's the total number of product vendors that satisfy a filter I post?
  - id: ProductVendors_QueryEntityInformation
    intent: Get product vendors entity information
    question: What does Autotask PSA report about the product vendors entity itself?
  - id: ProductVendors_QueryFieldDefinitions
    intent: List standard fields of product vendors
    question: Which standard fields does a product vendor record have?
  - id: ProductVendors_QueryUserDefinedFieldDefinitions
    intent: List custom fields defined on product vendors
    question: What user-defined fields has my account added to product vendors?
  phrasing_ops: 8
  slug: kaseya-productvendors-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProductVendorsChild API from Kaseya — 5 operation(s) for productvendorschild.
  name: Kaseya Product Vendors Child API
  phrasing_intents:
  - id: ProductVendorsChild_Query
    intent: List vendors for a product
    question: Which vendors are set up for a particular product?
  - id: ProductVendorsChild_UpdateEntity
    intent: Replace a vendor entry on a product
    question: How do I overwrite a single vendor entry on a product?
  - id: ProductVendorsChild_CreateEntity
    intent: Add a vendor to a product
    question: How do I add a new vendor to a product?
  - id: ProductVendorsChild_PatchEntity
    intent: Update a vendor entry on a product
    question: Can I change just the vendor cost on a product's vendor entry?
  - id: ProductVendorsChild_QueryItem
    intent: Get one vendor entry on a product
    question: What vendor cost and part number does a specific vendor entry have?
  - id: ProductVendorsChild_QueryEntityInformation
    intent: Get vendor entity metadata
    question: What fields does the vendor entity on a product have?
  - id: ProductVendorsChild_QueryFieldDefinitions
    intent: List fields of the vendor entity
    question: Which fields are available on the vendor entity of a product?
  - id: ProductVendorsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of the vendor entity
    question: What user-defined fields exist on the vendor entity of a product?
  phrasing_ops: 8
  slug: kaseya-productvendorschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProjectAttachments API from Kaseya — 5 operation(s) for projectattachments.
  name: Kaseya Project Attachments API
  phrasing_intents:
  - id: ProjectAttachments_QueryEntityInformation
    intent: Get the entity information for project attachments
    question: What does the project attachments entity look like, and which fields can I query?
  - id: ProjectAttachments_QueryFieldDefinitions
    intent: Get the field definitions for project attachments
    question: Which fields are defined on project attachments?
  - id: ProjectAttachments_UrlParameterQuery
    intent: Search project attachments by text
    question: How do I search project attachments by text?
  - id: ProjectAttachments_Query
    intent: Query project attachments with a filter
    question: Can I filter project attachments with a query?
  - id: ProjectAttachments_QueryItem
    intent: Get a project attachment
    question: How do I fetch one project attachment by ID?
  - id: ProjectAttachments_UrlParameterQueryCount
    intent: Count project attachments by text
    question: How many project attachments match a keyword?
  - id: ProjectAttachments_QueryCount
    intent: Count project attachments matching a filter
    question: Can I count project attachments that match a filter?
  phrasing_ops: 7
  slug: kaseya-projectattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProjectAttachmentsChild API from Kaseya — 2 operation(s) for projectattachmentschild.
  name: Kaseya Project Attachments Child API
  phrasing_intents:
  - id: ProjectAttachmentsChild_Query
    intent: List attachments on a project
    question: What files are attached to a project?
  - id: ProjectAttachmentsChild_CreateEntity
    intent: Attach a file to a project
    question: How do I attach a document to a project?
  - id: ProjectAttachmentsChild_QueryItem
    intent: Get one project attachment
    question: Can I fetch a single attachment on a project?
  - id: ProjectAttachmentsChild_DeleteEntity
    intent: Remove an attachment from a project
    question: How do I remove a file from a project?
  phrasing_ops: 4
  slug: kaseya-projectattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProjectCharges API from Kaseya — 6 operation(s) for projectcharges.
  name: Kaseya Project Charges API
  phrasing_intents:
  - id: ProjectCharges_UrlParameterQuery
    intent: Search project charges with a GET query
    question: How do I find project charges by a search term using a GET request?
  - id: ProjectCharges_Query
    intent: Search project charges with a POST body
    question: Can I filter project charges with a JSON body in a POST request?
  - id: ProjectCharges_QueryItem
    intent: Get one project charge
    question: How do I look up a single project charge by ID?
  - id: ProjectCharges_UrlParameterQueryCount
    intent: Count project charges with a GET query
    question: How many project charges match a search term using a GET request?
  - id: ProjectCharges_QueryCount
    intent: Count project charges with a POST body
    question: Can I count project charges with a JSON body in a POST request?
  - id: ProjectCharges_QueryEntityInformation
    intent: Get the project charges entity information
    question: Which fields and relationships make up project charges?
  - id: ProjectCharges_QueryFieldDefinitions
    intent: List fields on project charges
    question: What are the standard fields on project charges?
  - id: ProjectCharges_QueryUserDefinedFieldDefinitions
    intent: List project charges user defined fields
    question: Which user defined fields exist for project charges?
  phrasing_ops: 8
  slug: kaseya-projectcharges-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProjectChargesChild API from Kaseya — 5 operation(s) for projectchargeschild.
  name: Kaseya Project Charges Child API
  phrasing_intents:
  - id: ProjectChargesChild_Query
    intent: List charges on a project
    question: What charges have been posted to a project?
  - id: ProjectChargesChild_UpdateEntity
    intent: Replace all charges on a project
    question: How do I overwrite every charge line on a project?
  - id: ProjectChargesChild_CreateEntity
    intent: Add charges to a project
    question: How do I add a new charge to a project?
  - id: ProjectChargesChild_PatchEntity
    intent: Change a project charge
    question: How do I change the amount of one charge on a project?
  - id: ProjectChargesChild_QueryItem
    intent: Get one project charge
    question: What is the amount of a specific charge on a project?
  - id: ProjectChargesChild_DeleteEntity
    intent: Delete a project charge
    question: How do I remove a charge line from a project?
  - id: ProjectChargesChild_QueryEntityInformation
    intent: Get project charge field definitions
    question: Which fields can I set on a project charge?
  - id: ProjectChargesChild_QueryFieldDefinitions
    intent: List project charge field definitions
    question: What fields does a project charge record have?
  phrasing_ops: 9
  slug: kaseya-projectchargeschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProjectNoteAttachments API from Kaseya — 5 operation(s) for projectnoteattachments.
  name: Kaseya Project Note Attachments API
  phrasing_intents:
  - id: ProjectNoteAttachments_QueryEntityInformation
    intent: Get project note attachment entity information
    question: What does the entity information for project note attachments tell me about this resource?
  - id: ProjectNoteAttachments_QueryFieldDefinitions
    intent: List project note attachment field definitions
    question: What field definitions exist for project note attachments?
  - id: ProjectNoteAttachments_UrlParameterQuery
    intent: Search note attachments by text
    question: How do I find note attachments that mention a keyword?
  - id: ProjectNoteAttachments_Query
    intent: Query note attachments with a body filter
    question: Can I filter note attachments with a JSON body filter?
  - id: ProjectNoteAttachments_QueryItem
    intent: Get a note attachment
    question: How do I fetch one project note attachment by ID?
  - id: ProjectNoteAttachments_UrlParameterQueryCount
    intent: Count note attachments by text
    question: How many note attachments mention a keyword?
  - id: ProjectNoteAttachments_QueryCount
    intent: Count project note attachments
    question: How many project note attachments matching a filter exist?
  phrasing_ops: 7
  slug: kaseya-projectnoteattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProjectNoteAttachmentsChild API from Kaseya — 2 operation(s) for projectnoteattachmentschild.
  name: Kaseya Project Note Attachments Child API
  phrasing_intents:
  - id: ProjectNoteAttachmentsChild_Query
    intent: List attachments on a project note
    question: What files have been attached to a project note?
  - id: ProjectNoteAttachmentsChild_CreateEntity
    intent: Attach a file to a project note
    question: How do I attach a file to a project note?
  - id: ProjectNoteAttachmentsChild_QueryItem
    intent: Get one attachment on a project note
    question: Can I download a single attachment that was added to a project note?
  - id: ProjectNoteAttachmentsChild_DeleteEntity
    intent: Remove an attachment from a project note
    question: How do I remove a file from a project note?
  phrasing_ops: 4
  slug: kaseya-projectnoteattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProjectNotes API from Kaseya — 6 operation(s) for projectnotes.
  name: Kaseya Project Notes API
  phrasing_intents:
  - id: ProjectNotes_UrlParameterQuery
    intent: Search project notes with a GET query
    question: Can I search project notes by a text query using a GET request?
  - id: ProjectNotes_Query
    intent: Search project notes with a POST body
    question: Can I search project notes with a filter in a POST body?
  - id: ProjectNotes_QueryItem
    intent: Get one project note
    question: Can I fetch a single project note by its ID?
  - id: ProjectNotes_UrlParameterQueryCount
    intent: Count project notes with a GET query
    question: How many project notes match a search term?
  - id: ProjectNotes_QueryCount
    intent: Count project notes with a POST filter
    question: How many project notes does a POST count query return for a given filter?
  - id: ProjectNotes_QueryEntityInformation
    intent: Get project notes entity information
    question: What general metadata does the project notes entity expose?
  - id: ProjectNotes_QueryFieldDefinitions
    intent: List project notes field definitions
    question: Which standard fields make up a project note?
  - id: ProjectNotes_QueryUserDefinedFieldDefinitions
    intent: List project notes user-defined fields
    question: Which user-defined fields exist on project notes?
  phrasing_ops: 8
  slug: kaseya-projectnotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ProjectNotesChild API from Kaseya — 5 operation(s) for projectnoteschild.
  name: Kaseya Project Notes Child API
  phrasing_intents:
  - id: ProjectNotesChild_Query
    intent: List notes on a project
    question: What notes have been added to a project?
  - id: ProjectNotesChild_UpdateEntity
    intent: Replace a project note
    question: How do I overwrite a project note's title and description?
  - id: ProjectNotesChild_CreateEntity
    intent: Add a note to a project
    question: How do I add a note to a project?
  - id: ProjectNotesChild_PatchEntity
    intent: Edit a project note
    question: How do I change just the title of a project note?
  - id: ProjectNotesChild_QueryItem
    intent: Get one project note
    question: How do I read a single note on a project?
  - id: ProjectNotesChild_QueryEntityInformation
    intent: Get project note metadata
    question: What metadata does the project notes entity have?
  - id: ProjectNotesChild_QueryFieldDefinitions
    intent: List fields of project notes
    question: Which fields make up a project note?
  - id: ProjectNotesChild_QueryUserDefinedFieldDefinitions
    intent: Get the user defined field definitions for project notes
    question: What user defined fields can be set on project notes?
  phrasing_ops: 8
  slug: kaseya-projectnoteschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Projects API from Kaseya — 10 operation(s) for projects.
  name: Kaseya Projects API
  phrasing_intents:
  - id: Projects_UrlParameterQuery
    intent: Search projects with a GET query
    question: How do I find projects matching a search term with a URL parameter?
  - id: Projects_Query
    intent: Search projects with a POST body
    question: Can I search projects with a JSON body instead of URL parameters?
  - id: Projects_QueryItem
    intent: Get one project
    question: How do I look up a single project by its ID?
  - id: Projects_UrlParameterQueryCount
    intent: Count projects matching a search
    question: How many projects match a given search term?
  - id: Projects_QueryCount
    intent: Count projects with a POST body
    question: Can I count projects using a JSON body instead of URL parameters?
  - id: Projects_UpdateEntity
    intent: Replace a project record
    question: How do I overwrite a project's estimated revenue and hours?
  - id: Projects_CreateEntity
    intent: Create a project
    question: How do I create a new project with a name and start date?
  - id: Projects_PatchEntity
    intent: Update fields on a project
    question: Can I change just a project's status without resending the whole record?
  phrasing_ops: 14
  slug: kaseya-projects-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PurchaseApprovals API from Kaseya — 7 operation(s) for purchaseapprovals.
  name: Kaseya Purchase Approvals API
  phrasing_intents:
  - id: PurchaseApprovals_UrlParameterQuery
    intent: Search purchase approvals by keyword
    question: How do I find purchase approvals that match a keyword?
  - id: PurchaseApprovals_Query
    intent: Query purchase approvals with a filter
    question: Can I filter purchase approvals with a JSON filter expression?
  - id: PurchaseApprovals_QueryItem
    intent: Get one purchase approval
    question: How do I look up a single purchase approval by ID?
  - id: PurchaseApprovals_UrlParameterQueryCount
    intent: Count purchase approvals matching a keyword
    question: How many purchase approvals match a keyword?
  - id: PurchaseApprovals_QueryCount
    intent: Count purchase approvals with a JSON filter
    question: How many purchase approvals fit a JSON filter I define?
  - id: PurchaseApprovals_UpdateEntity
    intent: Approve or reject a purchase approval
    question: How do I approve a purchase approval?
  - id: PurchaseApprovals_PatchEntity
    intent: Partially update a purchase approval
    question: Can I change just the cost type of a purchase approval?
  - id: PurchaseApprovals_QueryEntityInformation
    intent: Get purchase approvals entity information
    question: What general metadata does the purchase approvals entity expose?
  phrasing_ops: 10
  slug: kaseya-purchaseapprovals-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PurchaseOrderItemReceiving API from Kaseya — 6 operation(s) for purchaseorderitemreceiving.
  name: Kaseya Purchase Order Item Receiving API
  phrasing_intents:
  - id: PurchaseOrderItemReceiving_UrlParameterQuery
    intent: Search purchase order item receiving records
    question: How do I search purchase order item receiving records by text?
  - id: PurchaseOrderItemReceiving_Query
    intent: Query purchase order item receiving records
    question: Can I filter purchase order item receiving records with a POST query?
  - id: PurchaseOrderItemReceiving_QueryItem
    intent: Get one purchase order item receiving record
    question: How do I look up a single purchase order item receiving record?
  - id: PurchaseOrderItemReceiving_UrlParameterQueryCount
    intent: Count purchase order item receiving records
    question: How many purchase order item receiving records match a search?
  - id: PurchaseOrderItemReceiving_QueryCount
    intent: Count purchase order item receiving records
    question: Can I count receiving records that match a filter?
  - id: PurchaseOrderItemReceiving_QueryEntityInformation
    intent: Get the purchase order item receiving entity
    question: What fields does the purchase order item receiving entity have?
  - id: PurchaseOrderItemReceiving_QueryFieldDefinitions
    intent: List fields on purchase order item receiving
    question: Which fields are on the purchase order item receiving record?
  - id: PurchaseOrderItemReceiving_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions for item receiving
    question: What custom fields has my team added to purchase order item receiving records?
  phrasing_ops: 8
  slug: kaseya-purchaseorderitemreceiving-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PurchaseOrderItemReceivingChild API from Kaseya — 5 operation(s) for purchaseorderitemreceivingchild.
  name: Kaseya Purchase Order Item Receiving Child API
  phrasing_intents:
  - id: PurchaseOrderItemReceivingChild_Query
    intent: List receiving records for a purchase order item
    question: How do I see what has been received against a purchase order item?
  - id: PurchaseOrderItemReceivingChild_CreateEntity
    intent: Receive a purchase order item
    question: How do I record that I received some of a purchase order item?
  - id: PurchaseOrderItemReceivingChild_QueryItem
    intent: Get one receiving record for a PO item
    question: What does one receiving record for a purchase order item show?
  - id: PurchaseOrderItemReceivingChild_QueryEntityInformation
    intent: Get receiving details for a purchase order item
    question: How many of a purchase order item have I already received?
  - id: PurchaseOrderItemReceivingChild_QueryFieldDefinitions
    intent: List receiving record fields for a PO item
    question: Which fields make up a purchase order item receiving record?
  - id: PurchaseOrderItemReceivingChild_QueryUserDefinedFieldDefinitions
    intent: List user defined fields for purchase item receiving
    question: Which user defined fields can I set on a purchase item receiving record?
  phrasing_ops: 6
  slug: kaseya-purchaseorderitemreceivingchild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PurchaseOrderItems API from Kaseya — 6 operation(s) for purchaseorderitems.
  name: Kaseya Purchase Order Items API
  phrasing_intents:
  - id: PurchaseOrderItems_UrlParameterQuery
    intent: Search purchase order items by text
    question: How do I find purchase order items that contain a given text?
  - id: PurchaseOrderItems_Query
    intent: Search purchase order items with a POST body
    question: Can I filter purchase order items with a POST body and a filter expression?
  - id: PurchaseOrderItems_QueryItem
    intent: Get one purchase order item
    question: How do I look up a single purchase order item by ID?
  - id: PurchaseOrderItems_UrlParameterQueryCount
    intent: Count purchase order items by text
    question: How many purchase order items match a given text?
  - id: PurchaseOrderItems_QueryCount
    intent: Count purchase order items with a filter
    question: How many purchase order items does a POST filter body match in Autotask?
  - id: PurchaseOrderItems_QueryEntityInformation
    intent: Get purchase order items entity information
    question: What entity information does the purchase order items endpoint expose?
  - id: PurchaseOrderItems_QueryFieldDefinitions
    intent: List purchase order item field definitions
    question: Which standard fields are available on purchase order items?
  - id: PurchaseOrderItems_QueryUserDefinedFieldDefinitions
    intent: List purchase order item user defined fields
    question: Which user defined fields exist on purchase order items?
  phrasing_ops: 8
  slug: kaseya-purchaseorderitems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The PurchaseOrderItemsChild API from Kaseya — 5 operation(s) for purchaseorderitemschild.
  name: Kaseya Purchase Order Items Child API
  phrasing_intents:
  - id: PurchaseOrderItemsChild_Query
    intent: List items on a purchase order
    question: What line items are on a purchase order?
  - id: PurchaseOrderItemsChild_UpdateEntity
    intent: Update items on a purchase order
    question: How do I change the quantity on an item in an existing purchase order?
  - id: PurchaseOrderItemsChild_CreateEntity
    intent: Add items to a purchase order
    question: How do I add a new line item to a purchase order?
  - id: PurchaseOrderItemsChild_PatchEntity
    intent: Change selected items on a purchase order
    question: How do I change the quantity of one item on a purchase order?
  - id: PurchaseOrderItemsChild_QueryItem
    intent: Get one item on a purchase order
    question: What product and quantity is on a specific line item of a PO?
  - id: PurchaseOrderItemsChild_QueryEntityInformation
    intent: Get PO items metadata
    question: What fields can I set on a purchase order item?
  - id: PurchaseOrderItemsChild_QueryFieldDefinitions
    intent: List PO item fields
    question: Which fields are available when adding a purchase order item?
  - id: PurchaseOrderItemsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined PO item fields
    question: What custom fields are defined on purchase order items?
  phrasing_ops: 8
  slug: kaseya-purchaseorderitemschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdAccountCodes API from Kaseya — 2 operation(s) for qbdaccountcodes.
  name: Kaseya Qbd Account Codes API
  phrasing_intents:
  - id: GetAccountCodes
    intent: List QuickBooks account codes
    question: Which QuickBooks account codes exist for my tenant?
  - id: ImportAccountCodes
    intent: Import QuickBooks account codes
    question: Can I push my internal account codes into QuickBooks?
  - id: GetAccountCodesByIds
    intent: Get QuickBooks account codes by number
    question: What are the account codes for a given list of numbers?
  phrasing_ops: 3
  slug: kaseya-qbdaccountcodes-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdBills API from Kaseya — 2 operation(s) for qbdbills.
  name: Kaseya Qbd Bills API
  phrasing_intents:
  - id: GetBills
    intent: List QuickBooks bills
    question: Which bills have been synced from QuickBooks to Kaseya?
  - id: UpdateBillQbReference
    intent: Update a bill's QuickBooks reference
    question: How do I set the QuickBooks reference on a bill?
  - id: GetBillDetails
    intent: Get details of QuickBooks bills
    question: What are the details of specific bills synced from QuickBooks?
  phrasing_ops: 3
  slug: kaseya-qbdbills-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdClasses API from Kaseya — 2 operation(s) for qbdclasses.
  name: Kaseya Qbd Classes API
  phrasing_intents:
  - id: ImportClassLists
    intent: Import QuickBooks class lists
    question: How do I sync QuickBooks class lists into Kaseya?
  - id: GetClassLists
    intent: List QuickBooks class lists
    question: Which class lists are set up in QuickBooks for my tenant?
  - id: GetClassListsByIds
    intent: Get QuickBooks class lists by id
    question: Can I fetch several QuickBooks class lists by their numbers?
  phrasing_ops: 3
  slug: kaseya-qbdclasses-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdClients API from Kaseya — 2 operation(s) for qbdclients.
  name: Kaseya Qbd Clients API
  phrasing_intents:
  - id: ImportClients
    intent: Import QuickBooks clients
    question: How do I bring my QuickBooks customers into Kaseya?
  - id: GetClients
    intent: List QuickBooks clients
    question: Which QuickBooks customers are set up in my tenant?
  - id: GetClientByIds
    intent: Get QuickBooks clients by account number
    question: Can I look up QuickBooks customers by account number?
  phrasing_ops: 3
  slug: kaseya-qbdclients-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdDiscounts API from Kaseya — 2 operation(s) for qbddiscounts.
  name: Kaseya Qbd Discounts API
  phrasing_intents:
  - id: ImportDiscounts
    intent: Import QuickBooks discounts
    question: How do I push new discounts into QuickBooks?
  - id: GetDiscounts
    intent: List QuickBooks discounts
    question: Which discounts are set up in QuickBooks for a tenant?
  - id: GetDiscountsByIds
    intent: Get QuickBooks discounts by item number
    question: Can I fetch QuickBooks discounts for specific item numbers?
  phrasing_ops: 3
  slug: kaseya-qbddiscounts-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdExpenses API from Kaseya — 2 operation(s) for qbdexpenses.
  name: Kaseya Qbd Expenses API
  phrasing_intents:
  - id: ImportExpenses
    intent: Import QuickBooks expenses
    question: How do I import QuickBooks expenses into BMS?
  - id: GetExpenses
    intent: List QuickBooks expenses
    question: How do I pull QuickBooks expenses into Kaseya BMS?
  - id: GetExpensesByIds
    intent: Get QuickBooks expenses by item number
    question: How do I fetch QuickBooks expenses by item number?
  phrasing_ops: 3
  slug: kaseya-qbdexpenses-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdIntegration API from Kaseya — 2 operation(s) for qbdintegration.
  name: Kaseya Qbd Integration API
  phrasing_intents:
  - id: GetJobInfo
    intent: Check a QuickBooks sync job
    question: Has my QuickBooks sync job finished?
  - id: PostEntityMappings
    intent: Map entities for QuickBooks sync
    question: How do I map my Kaseya entities to QuickBooks entities?
  phrasing_ops: 2
  slug: kaseya-qbdintegration-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdInvoices API from Kaseya — 2 operation(s) for qbdinvoices.
  name: Kaseya Qbd Invoices API
  phrasing_intents:
  - id: GetInvoices
    intent: List QuickBooks invoices
    question: Which QuickBooks invoices have been synced to Kaseya?
  - id: UpdateInvoiceQbReference
    intent: Update a QuickBooks reference on an invoice
    question: How do I link an invoice to a QuickBooks transaction ID?
  - id: GetInvoiceDetails
    intent: Get details of QuickBooks invoices
    question: What are the line items on a QuickBooks invoice?
  phrasing_ops: 3
  slug: kaseya-qbdinvoices-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdPayments API from Kaseya — 1 operation(s) for qbdpayments.
  name: Kaseya Qbd Payments API
  phrasing_intents:
  - id: ImportPayments
    intent: Import payments into QuickBooks Desktop
    question: How do I import payments from my accounting system into QuickBooks Desktop?
  phrasing_ops: 1
  slug: kaseya-qbdpayments-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdProducts API from Kaseya — 2 operation(s) for qbdproducts.
  name: Kaseya Qbd Products API
  phrasing_intents:
  - id: ImportProducts
    intent: Import QuickBooks products
    question: How do I sync new QuickBooks products into Kaseya?
  - id: GetProducts
    intent: List QuickBooks products
    question: Which products are synced from QuickBooks into my tenant?
  - id: GetProductsByIds
    intent: Get QBO products by item number
    question: Can I fetch the product records from QuickBooks for a batch of item numbers?
  phrasing_ops: 3
  slug: kaseya-qbdproducts-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdReimbursements API from Kaseya — 2 operation(s) for qbdreimbursements.
  name: Kaseya Qbd Reimbursements API
  phrasing_intents:
  - id: GetReimbursements
    intent: List QuickBooks reimbursements
    question: Which employee reimbursements were posted to QuickBooks in a date range?
  - id: UpdateReimbursementQbReference
    intent: Set QuickBooks reference on reimbursements
    question: How do I record the QuickBooks reference number on a reimbursement?
  - id: GetReimbursementDetails
    intent: Get details of QuickBooks reimbursements
    question: What are the details of specific QuickBooks reimbursements?
  phrasing_ops: 3
  slug: kaseya-qbdreimbursements-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdSalesTaxItems API from Kaseya — 2 operation(s) for qbdsalestaxitems.
  name: Kaseya Qbd Sales Tax Items API
  phrasing_intents:
  - id: GetSalesTaxItems
    intent: List QuickBooks sales tax items
    question: Which sales tax items are set up in QuickBooks for my tenant?
  - id: GetSalesTaxItemsByIds
    intent: Get QuickBooks sales tax items by id
    question: How do I fetch several sales tax items by their ids?
  phrasing_ops: 2
  slug: kaseya-qbdsalestaxitems-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdServices API from Kaseya — 2 operation(s) for qbdservices.
  name: Kaseya Qbd Services API
  phrasing_intents:
  - id: ImportServices
    intent: Import QuickBooks services
    question: How do I import new services into QuickBooks from Kaseya?
  - id: GetServices
    intent: List QuickBooks services
    question: Which services are available in QuickBooks for my tenant?
  - id: GetServicesByIds
    intent: Get QuickBooks services by item number
    question: How do I fetch QuickBooks services by their item numbers?
  phrasing_ops: 3
  slug: kaseya-qbdservices-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdVendors API from Kaseya — 2 operation(s) for qbdvendors.
  name: Kaseya Qbd Vendors API
  phrasing_intents:
  - id: ImportVendors
    intent: Import QuickBooks vendors
    question: How do I push QuickBooks vendors into Kaseya Business Manager?
  - id: GetVendors
    intent: List QuickBooks vendors
    question: How do I pull QuickBooks vendors into Kaseya Business Manager?
  - id: GetVendorsByIds
    intent: Get QuickBooks vendors by account number
    question: How do I look up QuickBooks vendors by account number?
  phrasing_ops: 3
  slug: kaseya-qbdvendors-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QbdWorkTypes API from Kaseya — 2 operation(s) for qbdworktypes.
  name: Kaseya Qbd Work Types API
  phrasing_intents:
  - id: ImportWorkTypes
    intent: Import QuickBooks work types
    question: How do I import QuickBooks work types into Kaseya?
  - id: GetWorkTypes
    intent: List QuickBooks work types
    question: Which work types are set up in QuickBooks for my tenant?
  - id: GetWorkTypesByIds
    intent: Get QuickBooks work types by item number
    question: Can I fetch QuickBooks work types by their item numbers?
  phrasing_ops: 3
  slug: kaseya-qbdworktypes-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Queues API from Kaseya — 1 operation(s) for queues.
  name: Kaseya Queues API
  phrasing_intents:
  - id: GetQueueLookups
    intent: Look up queue IDs and names
    question: Which queue IDs and names are available for routing?
  phrasing_ops: 1
  slug: kaseya-queues-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The QueueTickets API from Kaseya — 2 operation(s) for queuetickets.
  name: Kaseya Queue Tickets API
  phrasing_intents:
  - id: GetQueueTickets
    intent: List tickets in a service desk queue
    question: Which tickets are in my service desk queue right now?
  - id: SearchQueueTickets
    intent: Search queue tickets with a request body
    question: Can I search queue tickets with a complex filter body?
  phrasing_ops: 2
  slug: kaseya-queuetickets-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Quotations API from Kaseya — 4 operation(s) for quotations.
  name: Kaseya Quotations API
  phrasing_intents:
  - id: GetQuotationsListSummary
    intent: List quotations summary
    question: Which quotations have I created this month?
  - id: GetQuotation
    intent: Get a quotation
    question: What are the details of one quotation?
  - id: GetLineItem
    intent: Get a quotation line item
    question: What is the unit price of a line item on a quotation?
  - id: PutQuotationLineItem
    intent: Update a quotation line item
    question: Can I change the unit price of an existing quotation line item?
  - id: PostQuotationLineItem
    intent: Add a line item to a quotation
    question: How do I add a new product line to a quotation?
  phrasing_ops: 5
  slug: kaseya-quotations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The QuoteItemsChild API from Kaseya — 5 operation(s) for quoteitemschild.
  name: Kaseya Quote Items Child API
  phrasing_intents:
  - id: QuoteItemsChild_Query
    intent: List items on a quote
    question: What line items are on a quote?
  - id: QuoteItemsChild_UpdateEntity
    intent: Replace all items on a quote
    question: How do I overwrite every line item on a quote at once?
  - id: QuoteItemsChild_CreateEntity
    intent: Add items to a quote
    question: How do I add a line item to a quote?
  - id: QuoteItemsChild_PatchEntity
    intent: Change selected items on a quote
    question: How do I change the quantity of one item on a quote?
  - id: QuoteItemsChild_QueryItem
    intent: Get one item on a quote
    question: What is the price of a specific item on a quote?
  - id: QuoteItemsChild_DeleteEntity
    intent: Remove an item from a quote
    question: How do I delete a line item from a quote?
  - id: QuoteItemsChild_QueryEntityInformation
    intent: Get quote item metadata
    question: What fields can a quote item have?
  - id: QuoteItemsChild_QueryFieldDefinitions
    intent: List quote item fields
    question: Which fields are defined on quote items?
  phrasing_ops: 9
  slug: kaseya-quoteitemschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The QuoteLocations API from Kaseya — 7 operation(s) for quotelocations.
  name: Kaseya Quote Locations API
  phrasing_intents:
  - id: QuoteLocations_UrlParameterQuery
    intent: Search quote locations by name
    question: How do I find a quote location by its name?
  - id: QuoteLocations_Query
    intent: Search quote locations with a POST body
    question: Can I filter quote locations with a POST body search?
  - id: QuoteLocations_QueryItem
    intent: Get a quote location
    question: How do I look up one quote location by ID?
  - id: QuoteLocations_UrlParameterQueryCount
    intent: Count quote locations by name
    question: How many quote locations match a name?
  - id: QuoteLocations_QueryCount
    intent: Count quote locations with a body filter
    question: How many quote locations does my POST filter return, without fetching the records?
  - id: QuoteLocations_UpdateEntity
    intent: Replace a quote location
    question: How do I overwrite a quote location's address?
  - id: QuoteLocations_CreateEntity
    intent: Create a quote location
    question: How do I add a new quote location?
  - id: QuoteLocations_PatchEntity
    intent: Update a quote location
    question: How do I change just the city of a quote location?
  phrasing_ops: 11
  slug: kaseya-quotelocations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Quotes API from Kaseya — 7 operation(s) for quotes.
  name: Kaseya Quotes API
  phrasing_intents:
  - id: Quotes_UrlParameterQuery
    intent: Search quotes with a URL query
    question: How do I find quotes matching a text search using a URL query?
  - id: Quotes_Query
    intent: Search quotes with a JSON body
    question: Can I send a JSON body to filter and sort my quotes?
  - id: Quotes_QueryItem
    intent: Get one quote
    question: How do I look up a single quote by its ID?
  - id: Quotes_UrlParameterQueryCount
    intent: Count quotes with a URL query
    question: How many quotes match a text search using a URL query?
  - id: Quotes_QueryCount
    intent: Count quotes matching a filter
    question: How many quotes currently exist in the system?
  - id: Quotes_UpdateEntity
    intent: Update a quote
    question: How do I change the approval status of an existing quote?
  - id: Quotes_CreateEntity
    intent: Create a quote
    question: How do I create a new quote for a customer?
  - id: Quotes_PatchEntity
    intent: Patch a quote
    question: Can I partially update a quote without resending all fields?
  phrasing_ops: 11
  slug: kaseya-quotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceAttachments API from Kaseya — 5 operation(s) for resourceattachments.
  name: Kaseya Resource Attachments API
  phrasing_intents:
  - id: ResourceAttachments_QueryEntityInformation
    intent: Get the entity information for resource attachments
    question: Which entities can I attach files to in the resource attachments API?
  - id: ResourceAttachments_QueryFieldDefinitions
    intent: Get field definitions for resource attachments
    question: What fields are available when attaching files to resources?
  - id: ResourceAttachments_UrlParameterQuery
    intent: Search resource attachments by keyword
    question: How do I find resource attachments that mention a keyword?
  - id: ResourceAttachments_Query
    intent: Search resource attachments with a POST body
    question: Can I filter resource attachments with a POST body search?
  - id: ResourceAttachments_QueryItem
    intent: Get one resource attachment
    question: How do I fetch a single resource attachment by ID?
  - id: ResourceAttachments_UrlParameterQueryCount
    intent: Count resource attachments matching a keyword
    question: How many resource attachments match a keyword?
  - id: ResourceAttachments_QueryCount
    intent: Count resource attachments using a JSON filter body
    question: How many resource attachments match a JSON filter in a POST body?
  phrasing_ops: 7
  slug: kaseya-resourceattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceAttachmentsChild API from Kaseya — 2 operation(s) for resourceattachmentschild.
  name: Kaseya Resource Attachments Child API
  phrasing_intents:
  - id: ResourceAttachmentsChild_Query
    intent: List attachments on a resource
    question: What files are attached to a contact or account?
  - id: ResourceAttachmentsChild_CreateEntity
    intent: Attach a file to a resource
    question: How do I attach a file to a contact or account?
  - id: ResourceAttachmentsChild_QueryItem
    intent: Get one resource attachment
    question: What are the details of a specific attachment on a resource?
  - id: ResourceAttachmentsChild_DeleteEntity
    intent: Delete an attachment from a resource
    question: How do I remove a file from a contact or account?
  phrasing_ops: 4
  slug: kaseya-resourceattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceDailyAvailabilities API from Kaseya — 6 operation(s) for resourcedailyavailabilities.
  name: Kaseya Resource Daily Availabilities API
  phrasing_intents:
  - id: ResourceDailyAvailabilities_UrlParameterQuery
    intent: Search resource daily availabilities by URL search
    question: How do I find a resource's daily availability by searching a URL parameter?
  - id: ResourceDailyAvailabilities_Query
    intent: Search resource daily availabilities with a POST body
    question: Can I filter resource daily availabilities with a POST body filter?
  - id: ResourceDailyAvailabilities_QueryItem
    intent: Get one resource daily availability record
    question: How do I look up a single resource's daily availability record?
  - id: ResourceDailyAvailabilities_UrlParameterQueryCount
    intent: Count resource daily availabilities by URL search
    question: How many resource daily availability records match a URL search?
  - id: ResourceDailyAvailabilities_QueryCount
    intent: Count daily availabilities using a filter body
    question: How many daily availability entries does my JSON filter body match, without returning them?
  - id: ResourceDailyAvailabilities_QueryEntityInformation
    intent: Get resource daily availability entity information
    question: What does the resource daily availability entity support in Autotask?
  - id: ResourceDailyAvailabilities_QueryFieldDefinitions
    intent: List standard fields of daily availability records
    question: Which standard fields are on a resource daily availability record?
  - id: ResourceDailyAvailabilities_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for daily availabilities
    question: What custom fields exist on resource daily availability records?
  phrasing_ops: 8
  slug: kaseya-resourcedailyavailabilities-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceDailyAvailabilitiesChild API from Kaseya — 5 operation(s) for resourcedailyavailabilitieschild.
  name: Kaseya Resource Daily Availabilities Child API
  phrasing_intents:
  - id: ResourceDailyAvailabilitiesChild_Query
    intent: List a resource's daily availability hours
    question: What hours is a resource available each day?
  - id: ResourceDailyAvailabilitiesChild_UpdateEntity
    intent: Replace a resource's daily availability
    question: How do I set a resource's daily availability hours for the week?
  - id: ResourceDailyAvailabilitiesChild_PatchEntity
    intent: Change a resource's daily availability hours
    question: Can I change just one day's availability for a resource?
  - id: ResourceDailyAvailabilitiesChild_QueryItem
    intent: Get one daily availability record
    question: What hours did a resource record for one day?
  - id: ResourceDailyAvailabilitiesChild_QueryEntityInformation
    intent: Get daily availability entity info
    question: What fields does a resource daily availability record have?
  - id: ResourceDailyAvailabilitiesChild_QueryFieldDefinitions
    intent: List daily availability fields
    question: Which fields make up a resource daily availability record?
  - id: ResourceDailyAvailabilitiesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined daily availability fields
    question: What user-defined fields exist on daily availability records?
  phrasing_ops: 7
  slug: kaseya-resourcedailyavailabilitieschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceRoleDepartments API from Kaseya — 6 operation(s) for resourceroledepartments.
  name: Kaseya Resource Role Departments API
  phrasing_intents:
  - id: ResourceRoleDepartments_UrlParameterQuery
    intent: Search resource role departments by name
    question: How do I find a resource role department by its name?
  - id: ResourceRoleDepartments_Query
    intent: Search resource role departments with a POST body
    question: Can I filter resource role departments with a POST body?
  - id: ResourceRoleDepartments_QueryItem
    intent: Get one resource role department
    question: How do I look up a single resource role department?
  - id: ResourceRoleDepartments_UrlParameterQueryCount
    intent: Count resource role departments matching a name
    question: How many resource role departments match a name?
  - id: ResourceRoleDepartments_QueryCount
    intent: Count resource role departments
    question: How many resource role department records exist?
  - id: ResourceRoleDepartments_QueryEntityInformation
    intent: Get resource role department entity info
    question: What general entity information is available for resource role departments?
  - id: ResourceRoleDepartments_QueryFieldDefinitions
    intent: List resource role department field definitions
    question: Which fields are defined on a resource role department?
  - id: ResourceRoleDepartments_QueryUserDefinedFieldDefinitions
    intent: List resource role department user-defined fields
    question: What user-defined fields exist on resource role departments?
  phrasing_ops: 8
  slug: kaseya-resourceroledepartments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceRoleDepartmentsChild API from Kaseya — 5 operation(s) for resourceroledepartmentschild.
  name: Kaseya Resource Role Departments Child API
  phrasing_intents:
  - id: ResourceRoleDepartmentsChild_Query
    intent: List role departments for a resource
    question: Which roles are assigned to a given resource?
  - id: ResourceRoleDepartmentsChild_UpdateEntity
    intent: Replace a role department assignment
    question: How do I overwrite an existing role department assignment?
  - id: ResourceRoleDepartmentsChild_CreateEntity
    intent: Assign a role department to a resource
    question: How do I assign a role to a resource?
  - id: ResourceRoleDepartmentsChild_PatchEntity
    intent: Change a role department assignment
    question: Can I make a partial change to an existing role department assignment?
  - id: ResourceRoleDepartmentsChild_QueryItem
    intent: Get one role department assignment
    question: What role is a specific role department assignment for?
  - id: ResourceRoleDepartmentsChild_QueryEntityInformation
    intent: Get role department entity information
    question: What are the entity details for role departments?
  - id: ResourceRoleDepartmentsChild_QueryFieldDefinitions
    intent: List role department fields
    question: Which fields make up a role department assignment?
  - id: ResourceRoleDepartmentsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined role department fields
    question: Which user-defined fields exist on role department assignments?
  phrasing_ops: 8
  slug: kaseya-resourceroledepartmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceRoleQueues API from Kaseya — 6 operation(s) for resourcerolequeues.
  name: Kaseya Resource Role Queues API
  phrasing_intents:
  - id: ResourceRoleQueues_UrlParameterQuery
    intent: Search resource role queues by keyword
    question: How do I find resource role queues that match a keyword?
  - id: ResourceRoleQueues_Query
    intent: Query resource role queues with a body filter
    question: Can I filter resource role queues with a JSON body?
  - id: ResourceRoleQueues_QueryItem
    intent: Get one resource role queue
    question: How do I look up a single resource role queue?
  - id: ResourceRoleQueues_UrlParameterQueryCount
    intent: Count resource role queues by keyword
    question: How many resource role queues match a keyword?
  - id: ResourceRoleQueues_QueryCount
    intent: Count role queues matching a JSON filter
    question: How many resource role queues match a filter I send in a POST body?
  - id: ResourceRoleQueues_QueryEntityInformation
    intent: Get the resource role queue entity information
    question: What does the resource role queue entity look like, and what does it support?
  - id: ResourceRoleQueues_QueryFieldDefinitions
    intent: List the fields of the resource role queue entity
    question: Which standard fields are on the resource role queue record?
  - id: ResourceRoleQueues_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of the resource role queue entity
    question: Which user-defined fields exist on the resource role queue record?
  phrasing_ops: 8
  slug: kaseya-resourcerolequeues-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceRoleQueuesChild API from Kaseya — 5 operation(s) for resourcerolequeueschild.
  name: Kaseya Resource Role Queues Child API
  phrasing_intents:
  - id: ResourceRoleQueuesChild_Query
    intent: List role queues for a resource
    question: Which queues are assigned to a given resource?
  - id: ResourceRoleQueuesChild_UpdateEntity
    intent: Replace a role queue assignment
    question: How do I overwrite a queue assignment for a resource?
  - id: ResourceRoleQueuesChild_CreateEntity
    intent: Assign a queue to a resource
    question: How do I assign a queue to a resource?
  - id: ResourceRoleQueuesChild_PatchEntity
    intent: Change a role queue assignment
    question: Can I change just one field of a queue assignment?
  - id: ResourceRoleQueuesChild_QueryItem
    intent: Get one role queue assignment
    question: Which queue is a specific role queue assignment assigned to?
  - id: ResourceRoleQueuesChild_QueryEntityInformation
    intent: Get role queue entity metadata
    question: What fields does the role queue entity have?
  - id: ResourceRoleQueuesChild_QueryFieldDefinitions
    intent: List role queue fields
    question: Which fields make up a role queue record?
  - id: ResourceRoleQueuesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined role queue fields
    question: What custom fields exist on role queue records?
  phrasing_ops: 8
  slug: kaseya-resourcerolequeueschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceRolesChild API from Kaseya — 5 operation(s) for resourceroleschild.
  name: Kaseya Resource Roles Child API
  phrasing_intents:
  - id: ResourceRolesChild_Query
    intent: List roles on a resource
    question: Which roles are assigned to a resource?
  - id: ResourceRolesChild_QueryItem
    intent: Get one role on a resource
    question: What are the details of a single role on a resource?
  - id: ResourceRolesChild_QueryEntityInformation
    intent: Get the entity info for a resource's roles
    question: What entity type do the roles on a resource belong to?
  - id: ResourceRolesChild_QueryFieldDefinitions
    intent: List fields of a resource's roles
    question: Which fields make up the roles on a resource?
  - id: ResourceRolesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of a resource's roles
    question: What user-defined fields exist on a resource's roles?
  phrasing_ops: 5
  slug: kaseya-resourceroleschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Resources API from Kaseya — 7 operation(s) for resources.
  name: Kaseya Resources API
  phrasing_intents:
  - id: Resources_UrlParameterQuery
    intent: Search resources with a GET query
    question: How do I search resources by a text query using URL parameters?
  - id: Resources_Query
    intent: Search resources with a POST body
    question: Can I filter resources with a POST body and include only certain fields?
  - id: Resources_QueryItem
    intent: Get a resource by ID
    question: How do I look up one resource by its ID?
  - id: Resources_UrlParameterQueryCount
    intent: Count resources with a GET query
    question: How many resources match a text query without a request body?
  - id: Resources_QueryCount
    intent: Count resources with a POST body
    question: Can I count resources that match a filter in a POST body?
  - id: Resources_UpdateEntity
    intent: Replace a resource record
    question: How do I overwrite a resource record with a full set of fields?
  - id: Resources_PatchEntity
    intent: Update fields of a resource
    question: Can I change just a resource's email address without resending the rest?
  - id: Resources_QueryEntityInformation
    intent: Get entity information for resources
    question: What can I do with the resources API?
  phrasing_ops: 10
  slug: kaseya-resources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceServiceDeskRoles API from Kaseya — 6 operation(s) for resourceservicedeskroles.
  name: Kaseya Resource Service Desk Roles API
  phrasing_intents:
  - id: ResourceServiceDeskRoles_UrlParameterQuery
    intent: Search service desk roles by name
    question: How do I find service desk roles whose name matches a keyword?
  - id: ResourceServiceDeskRoles_Query
    intent: Query service desk roles with a POST body
    question: Can I filter service desk roles with a POST body filter and include specific fields?
  - id: ResourceServiceDeskRoles_QueryItem
    intent: Get one service desk role
    question: How do I look up a single service desk role by ID?
  - id: ResourceServiceDeskRoles_UrlParameterQueryCount
    intent: Count service desk roles matching a keyword
    question: How many service desk roles match a given keyword?
  - id: ResourceServiceDeskRoles_QueryCount
    intent: Count service desk roles via POST body
    question: How many service desk roles are in my Autotask PSA instance?
  - id: ResourceServiceDeskRoles_QueryEntityInformation
    intent: Get service desk roles entity information
    question: What does the service desk roles entity look like in Autotask PSA?
  - id: ResourceServiceDeskRoles_QueryFieldDefinitions
    intent: Get service desk roles field definitions
    question: What fields make up a service desk role?
  - id: ResourceServiceDeskRoles_QueryUserDefinedFieldDefinitions
    intent: Get user-defined fields for service desk roles
    question: Which user-defined fields are on service desk roles?
  phrasing_ops: 8
  slug: kaseya-resourceservicedeskroles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceServiceDeskRolesChild API from Kaseya — 5 operation(s) for resourceservicedeskroleschild.
  name: Kaseya Resource Service Desk Roles Child API
  phrasing_intents:
  - id: ResourceServiceDeskRolesChild_Query
    intent: List a resource's service desk roles
    question: Which service desk roles are assigned to a resource?
  - id: ResourceServiceDeskRolesChild_UpdateEntity
    intent: Replace a resource's service desk roles
    question: How do I overwrite a resource's service desk roles?
  - id: ResourceServiceDeskRolesChild_CreateEntity
    intent: Add a service desk role to a resource
    question: How do I assign a new service desk role to a resource?
  - id: ResourceServiceDeskRolesChild_PatchEntity
    intent: Update a service desk role on a resource
    question: How do I change the active or default flag on an existing service desk role of a resource?
  - id: ResourceServiceDeskRolesChild_QueryItem
    intent: Get one service desk role of a resource
    question: What role ID and default flag does one service desk role have?
  - id: ResourceServiceDeskRolesChild_QueryEntityInformation
    intent: Get service desk roles metadata for a resource
    question: What metadata does the service desk roles entity have for a resource?
  - id: ResourceServiceDeskRolesChild_QueryFieldDefinitions
    intent: List Service Desk roles fields for a resource
    question: Which fields make up the Service Desk roles assignment on a resource?
  - id: ResourceServiceDeskRolesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined Service Desk role fields
    question: What user-defined fields are on the Service Desk roles for a resource?
  phrasing_ops: 8
  slug: kaseya-resourceservicedeskroleschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceSkills API from Kaseya — 6 operation(s) for resourceskills.
  name: Kaseya Resource Skills API
  phrasing_intents:
  - id: ResourceSkills_UrlParameterQuery
    intent: Search resource skills by name
    question: How do I find a resource skill by its name?
  - id: ResourceSkills_Query
    intent: Search resource skills with a POST body
    question: Can I filter resource skills with a JSON body in a POST request?
  - id: ResourceSkills_QueryItem
    intent: Get one resource skill
    question: How do I look up a single resource skill by ID?
  - id: ResourceSkills_UrlParameterQueryCount
    intent: Count resource skills by name
    question: How many resource skills match a given name?
  - id: ResourceSkills_QueryCount
    intent: Count resource skills using a JSON filter body
    question: How many resource skill records does my JSON filter body match?
  - id: ResourceSkills_QueryEntityInformation
    intent: Get resource skills entity information
    question: What general metadata does the resource skills entity expose?
  - id: ResourceSkills_QueryFieldDefinitions
    intent: List resource skills field definitions
    question: What are the standard resource skills fields and their data types?
  - id: ResourceSkills_QueryUserDefinedFieldDefinitions
    intent: List user-defined field definitions for resource skills
    question: What custom fields have been added to the resource skills entity?
  phrasing_ops: 8
  slug: kaseya-resourceskills-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceSkillsChild API from Kaseya — 5 operation(s) for resourceskillschild.
  name: Kaseya Resource Skills Child API
  phrasing_intents:
  - id: ResourceSkillsChild_Query
    intent: List a resource's skills
    question: What skills are assigned to a resource?
  - id: ResourceSkillsChild_UpdateEntity
    intent: Replace a resource's skills
    question: Can I overwrite a resource's skills with a new set?
  - id: ResourceSkillsChild_PatchEntity
    intent: Change a resource's skills
    question: Can I raise one skill level on a resource without touching the others?
  - id: ResourceSkillsChild_QueryItem
    intent: Get one skill on a resource
    question: What level is a specific skill on a resource?
  - id: ResourceSkillsChild_QueryEntityInformation
    intent: Get the skills entity definition
    question: What fields does the resource skills entity have?
  - id: ResourceSkillsChild_QueryFieldDefinitions
    intent: List the skills fields
    question: Which fields make up a resource skill record?
  - id: ResourceSkillsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined skills fields
    question: Which user-defined fields exist on the skills entity?
  phrasing_ops: 7
  slug: kaseya-resourceskillschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceTimeOffAdditional API from Kaseya — 3 operation(s) for resourcetimeoffadditional.
  name: Kaseya Resource Time Off Additional API
  phrasing_intents:
  - id: ResourceTimeOffAdditional_QueryEntityInformation
    intent: Get time-off record definitions
    question: What fields make up a time-off record?
  - id: ResourceTimeOffAdditional_QueryFieldDefinitions
    intent: List time-off field definitions
    question: Which fields are available on time-off records?
  - id: ResourceTimeOffAdditional_QueryUserDefinedFieldDefinitions
    intent: List time-off user-defined fields
    question: What custom fields exist on time-off records?
  phrasing_ops: 3
  slug: kaseya-resourcetimeoffadditional-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceTimeOffAdditionalChild API from Kaseya — 4 operation(s) for resourcetimeoffadditionalchild.
  name: Kaseya Resource Time Off Additional Child API
  phrasing_intents:
  - id: ResourceTimeOffAdditionalChild_Query
    intent: Get a resource's time-off additional entitlements
    question: How much additional vacation and sick time is a resource entitled to?
  - id: ResourceTimeOffAdditionalChild_UpdateEntity
    intent: Replace a resource's time-off additional entitlements
    question: How do I overwrite a resource's additional entitlements for the current and next year?
  - id: ResourceTimeOffAdditionalChild_PatchEntity
    intent: Change a resource's time-off additional entitlements
    question: How do I add a few hours of additional sick time to a resource's entitlements?
  - id: ResourceTimeOffAdditionalChild_QueryEntityInformation
    intent: Get time-off additional entitlements metadata
    question: What fields make up a resource's time-off additional entitlements?
  - id: ResourceTimeOffAdditionalChild_QueryFieldDefinitions
    intent: List fields of time-off additional entitlements
    question: Which fields are available on a resource's time-off additional entitlements?
  - id: ResourceTimeOffAdditionalChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of entitlements
    question: What user-defined fields exist on a resource's time-off additional entitlements?
  phrasing_ops: 6
  slug: kaseya-resourcetimeoffadditionalchild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceTimeOffApprovers API from Kaseya — 6 operation(s) for resourcetimeoffapprovers.
  name: Kaseya Resource Time Off Approvers API
  phrasing_intents:
  - id: ResourceTimeOffApprovers_UrlParameterQuery
    intent: Search time off approvers by keyword
    question: Who are the time off approvers for a given keyword?
  - id: ResourceTimeOffApprovers_Query
    intent: Search time off approvers with a POST body
    question: Can I filter time off approvers with a POST body filter?
  - id: ResourceTimeOffApprovers_QueryItem
    intent: Get one time off approver
    question: How do I look up a single time off approver by ID?
  - id: ResourceTimeOffApprovers_UrlParameterQueryCount
    intent: Count time off approvers matching a keyword
    question: How many time off approvers match a keyword?
  - id: ResourceTimeOffApprovers_QueryCount
    intent: Count time off approvers using a filter body
    question: How many time off approvers are there for a filter I send in a POST body?
  - id: ResourceTimeOffApprovers_QueryEntityInformation
    intent: Get the time-off approvers entity
    question: What type is the resource-time-off-approver record?
  - id: ResourceTimeOffApprovers_QueryFieldDefinitions
    intent: List queryable fields of time off approvers
    question: What columns does a time off approver record expose in the field definitions?
  - id: ResourceTimeOffApprovers_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on time-off approvers
    question: What custom fields are on time-off approver records?
  phrasing_ops: 8
  slug: kaseya-resourcetimeoffapprovers-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceTimeOffApproversChild API from Kaseya — 5 operation(s) for resourcetimeoffapproverschild.
  name: Kaseya Resource Time Off Approvers Child API
  phrasing_intents:
  - id: ResourceTimeOffApproversChild_Query
    intent: List time off approvers for a resource
    question: Who approves time off requests for a given resource?
  - id: ResourceTimeOffApproversChild_QueryItem
    intent: Get one time off approver for a resource
    question: What are the details of a specific time off approver on a resource?
  - id: ResourceTimeOffApproversChild_QueryEntityInformation
    intent: Get the time off approver entity definition
    question: What fields does the time off approver entity have?
  - id: ResourceTimeOffApproversChild_QueryFieldDefinitions
    intent: List time off approver fields
    question: Which fields make up a time off approver record?
  - id: ResourceTimeOffApproversChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on time off approvers
    question: What user-defined fields exist on time off approvers?
  phrasing_ops: 5
  slug: kaseya-resourcetimeoffapproverschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceTimeOffBalances API from Kaseya — 3 operation(s) for resourcetimeoffbalances.
  name: Kaseya Resource Time Off Balances API
  phrasing_intents:
  - id: ResourceTimeOffBalances_QueryEntityInformation
    intent: Get the time-off balance entity definition
    question: What fields make up the resource time-off balance record?
  - id: ResourceTimeOffBalances_QueryFieldDefinitions
    intent: List fields on the time-off balance record
    question: Which fields are on the resource time-off balance record?
  - id: ResourceTimeOffBalances_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on time-off balances
    question: What user-defined fields exist on the time-off balance record?
  phrasing_ops: 3
  slug: kaseya-resourcetimeoffbalances-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ResourceTimeOffBalancesChild API from Kaseya — 5 operation(s) for resourcetimeoffbalanceschild.
  name: Kaseya Resource Time Off Balances Child API
  phrasing_intents:
  - id: ResourceTimeOffBalancesChild_Query
    intent: List a resource's time off balances
    question: How much vacation time does a resource have left?
  - id: ResourceTimeOffBalancesChild_QueryItem
    intent: Get a resource's time off balance for one year
    question: How many vacation days does a resource have in a specific year?
  - id: ResourceTimeOffBalancesChild_QueryEntityInformation
    intent: Get time off balances entity info
    question: What fields does the time off balances entity have?
  - id: ResourceTimeOffBalancesChild_QueryFieldDefinitions
    intent: List time off balances fields
    question: What are the standard fields on a resource's time off balance?
  - id: ResourceTimeOffBalancesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined time off balance fields
    question: Which custom fields exist on a resource's time off balance?
  phrasing_ops: 5
  slug: kaseya-resourcetimeoffbalanceschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Rmm API from Kaseya — 3 operation(s) for rmm.
  name: Kaseya Rmm API
  phrasing_intents:
  - id: getV2RmmByIntegrationType
    intent: Get an RMM integration configuration
    question: What credentials and settings are stored for an RMM integration?
  - id: postV2RmmByIntegrationType
    intent: Create an RMM integration configuration
    question: How do I set up a new RMM integration with its own credentials?
  - id: putV2RmmByIntegrationType
    intent: Replace an RMM integration configuration
    question: How do I overwrite all settings of an RMM integration at once?
  - id: patchV2RmmByIntegrationType
    intent: Update an RMM integration configuration
    question: Can I disable an RMM integration without deleting it?
  - id: getV2RmmByIntegrationTypeMappingsByEntityType
    intent: List RMM mappings for an entity type
    question: Which PSA accounts are mapped to RMM records for a given entity type?
  - id: postV2RmmByIntegrationTypeMappingsByEntityType
    intent: Create an RMM mapping for an entity type
    question: How do I map a new entity type to an RMM integration?
  - id: deleteV2RmmByIntegrationTypeMappingsByEntityType
    intent: Delete an RMM mapping for an entity type
    question: How do I unmap an entity type from an RMM integration?
  - id: getV2RmmByIntegrationTypeMappingsStatusByJobId
    intent: Check RMM mapping job status
    question: Did my RMM mapping job finish successfully?
  phrasing_ops: 8
  slug: kaseya-rmm-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The RMMIntegration API from Kaseya — 10 operation(s) for rmmintegration.
  name: Kaseya RMM Integration API
  phrasing_intents:
  - id: GetRMMIntegrationStatus
    intent: Check an RMM integration's status
    question: Is my RMM integration active?
  - id: GetRMMSettings
    intent: Get RMM integration settings
    question: What RMM integrations are configured?
  - id: PostTickets
    intent: Create tickets in an RMM integration
    question: How do I send a new ticket to an RMM integration?
  - id: ResolveTickets
    intent: Resolve tickets in an RMM integration
    question: How do I mark tickets as resolved in an RMM integration?
  - id: DuplicateTickets
    intent: Duplicate tickets in an RMM integration
    question: How do I duplicate tickets in an RMM integration?
  - id: GetJobstatus
    intent: Check the status of an RMM job
    question: Is my RMM job finished?
  - id: PostAssets
    intent: Add assets to an RMM integration
    question: How do I add new assets to an RMM integration?
  - id: PutAssets
    intent: Update assets in an RMM integration
    question: How do I update existing assets in an RMM integration?
  phrasing_ops: 11
  slug: kaseya-rmmintegration-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The RMMIntegrationAlerts API from Kaseya — 1 operation(s) for rmmintegrationalerts.
  name: Kaseya RMM Integration Alerts API
  phrasing_intents:
  - id: PostAlert
    intent: Send an RMM alert to BMS
    question: How do I send an alert from an RMM tool into BMS?
  phrasing_ops: 1
  slug: kaseya-rmmintegrationalerts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Roles API from Kaseya — 8 operation(s) for roles.
  name: Kaseya Roles API
  phrasing_intents:
  - id: Roles_UrlParameterQuery
    intent: Search roles by name using query parameters
    question: How do I find a role by its name with a simple GET search?
  - id: Roles_Query
    intent: Search roles with a POST body filter
    question: Can I filter roles with a POST body filter instead of query parameters?
  - id: Roles_QueryItem
    intent: Get a role by ID
    question: How do I look up one role by its ID?
  - id: Roles_UrlParameterQueryCount
    intent: Count roles matching a query parameter search
    question: How many roles match a given name search?
  - id: Roles_QueryCount
    intent: Count roles matching a POST body filter
    question: How many roles match a filter I send in the POST body?
  - id: Roles_UpdateEntity
    intent: Replace a role's details
    question: How do I fully replace a role's hourly rate and description?
  - id: Roles_CreateEntity
    intent: Create a role
    question: How do I add a new role type for my technicians?
  - id: Roles_PatchEntity
    intent: Partially update a role
    question: Can I change just a role's hourly rate without resending the rest?
  phrasing_ops: 12
  slug: kaseya-roles-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The SalesAccelerator API from Kaseya — 2 operation(s) for salesaccelerator.
  name: Kaseya Sales Accelerator API
  phrasing_intents:
  - id: GetSalesAcceleratorSummary
    intent: Get a summary of sales accelerator data
    question: What does the sales accelerator dashboard summarize for my account?
  - id: GetSalesAcceleratorData
    intent: Get detailed sales accelerator data
    question: Where can I pull the full list of accelerator records for my account?
  phrasing_ops: 2
  slug: kaseya-salesaccelerator-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The SalesOrderAttachments API from Kaseya — 5 operation(s) for salesorderattachments.
  name: Kaseya Sales Order Attachments API
  phrasing_intents:
  - id: SalesOrderAttachments_QueryEntityInformation
    intent: Get the sales order attachment entity definition
    question: What is the primary key of the sales order attachments entity?
  - id: SalesOrderAttachments_QueryFieldDefinitions
    intent: List fields of the sales order attachments entity
    question: What are the field names and types for sales order attachments?
  - id: SalesOrderAttachments_UrlParameterQuery
    intent: Search sales order attachments by text
    question: How do I find sales order attachments by a keyword?
  - id: SalesOrderAttachments_Query
    intent: Query sales order attachments with a body filter
    question: Can I filter sales order attachments with a JSON body filter?
  - id: SalesOrderAttachments_QueryItem
    intent: Get one sales order attachment
    question: Can I fetch a single sales order attachment by ID?
  - id: SalesOrderAttachments_UrlParameterQueryCount
    intent: Count sales order attachments by text
    question: How many sales order attachments match a keyword?
  - id: SalesOrderAttachments_QueryCount
    intent: Count sales order attachments using a JSON filter
    question: How many sales order attachments match a JSON body filter?
  phrasing_ops: 7
  slug: kaseya-salesorderattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The SalesOrderAttachmentsChild API from Kaseya — 2 operation(s) for salesorderattachmentschild.
  name: Kaseya Sales Order Attachments Child API
  phrasing_intents:
  - id: SalesOrderAttachmentsChild_Query
    intent: List attachments on a sales order
    question: What files are attached to a sales order?
  - id: SalesOrderAttachmentsChild_CreateEntity
    intent: Attach a file to a sales order
    question: How do I attach a proposal or invoice to a sales order?
  - id: SalesOrderAttachmentsChild_QueryItem
    intent: Get one sales order attachment
    question: What is the title and size of a specific attachment on a sales order?
  - id: SalesOrderAttachmentsChild_DeleteEntity
    intent: Remove an attachment from a sales order
    question: How do I remove a file from a sales order?
  phrasing_ops: 4
  slug: kaseya-salesorderattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The SalesOrdersChild API from Kaseya — 5 operation(s) for salesorderschild.
  name: Kaseya Sales Orders Child API
  phrasing_intents:
  - id: SalesOrdersChild_Query
    intent: List sales orders for an opportunity
    question: What sales orders have been created against a given opportunity?
  - id: SalesOrdersChild_UpdateEntity
    intent: Replace a sales order's details
    question: How do I overwrite the billing and shipping addresses on a sales order?
  - id: SalesOrdersChild_PatchEntity
    intent: Change selected fields on a sales order
    question: Can I change just the shipping address on a sales order without resending the rest?
  - id: SalesOrdersChild_QueryItem
    intent: Get one sales order
    question: What are the details of a specific sales order?
  - id: SalesOrdersChild_QueryEntityInformation
    intent: Get sales order entity metadata
    question: What fields does the sales order entity support?
  - id: SalesOrdersChild_QueryFieldDefinitions
    intent: List sales order field definitions
    question: Which fields can I set on a sales order?
  - id: SalesOrdersChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on sales orders
    question: What user-defined fields exist on sales orders?
  phrasing_ops: 7
  slug: kaseya-salesorderschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Security API from Kaseya — 4 operation(s) for security.
  name: Kaseya Security API
  phrasing_intents:
  - id: Authenticate
    intent: Log in to the security API
    question: How do I authenticate into the BMS security API?
  - id: SsoStatus
    intent: Check single sign-on status
    question: Is single sign-on enabled for my tenant?
  - id: RefreshToken
    intent: Refresh an access token
    question: How do I get a new access token when the old one expires?
  - id: UserInfo
    intent: Get the current user's profile
    question: Who am I logged in as?
  phrasing_ops: 4
  slug: kaseya-security-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Service API from Kaseya — 8 operation(s) for service.
  name: Kaseya Service API
  phrasing_intents:
  - id: GetServicesLookup
    intent: Look up a service by name or ID
    question: Can I look up a service by its name?
  - id: GetService
    intent: Get a service
    question: What is the unit price and category of a service?
  - id: PutService
    intent: Update a service
    question: How do I change a service's unit price?
  - id: DeleteService
    intent: Delete a service
    question: How do I delete a service?
  - id: GetServiceInProgressJob
    intent: Check a service's background job
    question: Is there a background job running on a service?
  - id: PostService
    intent: Create a service
    question: How do I add a new service with a unit cost?
  - id: GetServicesList
    intent: Search services
    question: Which services match a filter?
  - id: DeleteServices
    intent: Delete several services at once
    question: Can I delete multiple services by ID in one call?
  phrasing_ops: 11
  slug: kaseya-service-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceBundles API from Kaseya — 7 operation(s) for servicebundles.
  name: Kaseya Service Bundles API
  phrasing_intents:
  - id: ServiceBundles_UrlParameterQuery
    intent: Search service bundles by name
    question: How do I find service bundles by name using the GET search parameter?
  - id: ServiceBundles_Query
    intent: Search service bundles with a POST body
    question: Can I send a complex service bundle search filter in a POST body?
  - id: ServiceBundles_QueryItem
    intent: Get one service bundle
    question: How do I look up a single service bundle by ID?
  - id: ServiceBundles_DeleteEntity
    intent: Delete a service bundle
    question: How do I delete a service bundle?
  - id: ServiceBundles_UrlParameterQueryCount
    intent: Count service bundles matching a name
    question: How many service bundles match a given name?
  - id: ServiceBundles_QueryCount
    intent: Count service bundles using a POST filter body
    question: How many service bundles match a filter I post in the request body?
  - id: ServiceBundles_UpdateEntity
    intent: Replace a service bundle
    question: How do I fully replace a service bundle's details?
  - id: ServiceBundles_CreateEntity
    intent: Create a service bundle
    question: How do I add a new service bundle to the catalog?
  phrasing_ops: 12
  slug: kaseya-servicebundles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceBundleServices API from Kaseya — 6 operation(s) for servicebundleservices.
  name: Kaseya Service Bundle Services API
  phrasing_intents:
  - id: ServiceBundleServices_UrlParameterQuery
    intent: Search service bundle services by name
    question: How do I find service bundle services by name?
  - id: ServiceBundleServices_Query
    intent: Query service bundle services with a filter
    question: Can I filter service bundle services with a JSON body?
  - id: ServiceBundleServices_QueryItem
    intent: Get a service bundle service
    question: How do I look up one service bundle service by ID?
  - id: ServiceBundleServices_UrlParameterQueryCount
    intent: Count service bundle services by name
    question: How many service bundle services match a name?
  - id: ServiceBundleServices_QueryCount
    intent: Count service bundle services by JSON filter
    question: What's the total of service bundle services that match a complex filter?
  - id: ServiceBundleServices_QueryEntityInformation
    intent: Get service bundle services entity info
    question: What does the service bundle services entity support in the Autotask PSA?
  - id: ServiceBundleServices_QueryFieldDefinitions
    intent: List service bundle services fields
    question: Which standard fields does the service bundle services table have?
  - id: ServiceBundleServices_QueryUserDefinedFieldDefinitions
    intent: List user-defined service bundle fields
    question: Which user-defined fields exist on service bundle services?
  phrasing_ops: 8
  slug: kaseya-servicebundleservices-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceBundleServicesChild API from Kaseya — 5 operation(s) for servicebundleserviceschild.
  name: Kaseya Service Bundle Services Child API
  phrasing_intents:
  - id: ServiceBundleServicesChild_Query
    intent: List services in a service bundle
    question: Which services are included in a given service bundle?
  - id: ServiceBundleServicesChild_CreateEntity
    intent: Add a service to a service bundle
    question: How do I add a new service line to an existing service bundle?
  - id: ServiceBundleServicesChild_QueryItem
    intent: Get one service in a service bundle
    question: What service is at a given service line ID on a bundle?
  - id: ServiceBundleServicesChild_DeleteEntity
    intent: Remove a service from a service bundle
    question: How do I remove a service line from a service bundle?
  - id: ServiceBundleServicesChild_QueryEntityInformation
    intent: Get service bundle service entity info
    question: What entity information does the service bundle services collection expose?
  - id: ServiceBundleServicesChild_QueryFieldDefinitions
    intent: List fields on service bundle services
    question: Which fields make up a service line on a service bundle?
  - id: ServiceBundleServicesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on service bundle services
    question: What user-defined fields exist on service bundle services?
  phrasing_ops: 7
  slug: kaseya-servicebundleserviceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCalls API from Kaseya — 7 operation(s) for servicecalls.
  name: Kaseya Service Calls API
  phrasing_intents:
  - id: ServiceCalls_UrlParameterQuery
    intent: Search service calls with a URL query
    question: How do I find service calls matching a search term in the URL query?
  - id: ServiceCalls_Query
    intent: Search service calls with a POST body
    question: Can I send a filter as JSON in a POST body to find service calls?
  - id: ServiceCalls_QueryItem
    intent: Get one service call
    question: How do I look up a single service call by its ID?
  - id: ServiceCalls_DeleteEntity
    intent: Delete a service call
    question: How do I delete a service call?
  - id: ServiceCalls_UrlParameterQueryCount
    intent: Count service calls with a URL query
    question: How many service calls match a search term in the URL query?
  - id: ServiceCalls_QueryCount
    intent: Count service calls with a POST body
    question: Can I count service calls using a filter in the POST body?
  - id: ServiceCalls_UpdateEntity
    intent: Replace a service call's details
    question: How do I overwrite a service call's status and duration?
  - id: ServiceCalls_CreateEntity
    intent: Create a service call
    question: How do I create a new service call for a customer?
  phrasing_ops: 12
  slug: kaseya-servicecalls-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCallTaskResources API from Kaseya — 6 operation(s) for servicecalltaskresources.
  name: Kaseya Service Call Task Resources API
  phrasing_intents:
  - id: ServiceCallTaskResources_UrlParameterQuery
    intent: Search service call task resources by URL parameter
    question: How do I search service call task resources with a simple URL parameter?
  - id: ServiceCallTaskResources_Query
    intent: Search service call task resources with a POST body
    question: Can I search service call task resources with a POST body filter?
  - id: ServiceCallTaskResources_QueryItem
    intent: Get one service call task resource
    question: How do I look up a single service call task by ID?
  - id: ServiceCallTaskResources_UrlParameterQueryCount
    intent: Count service call task resources by URL parameter
    question: How many service call task resources match a keyword in the URL search?
  - id: ServiceCallTaskResources_QueryCount
    intent: Count service call tasks
    question: How many service call tasks match my filter?
  - id: ServiceCallTaskResources_QueryEntityInformation
    intent: Get service call task entity information
    question: What actions and capabilities does the service call task resource support?
  - id: ServiceCallTaskResources_QueryFieldDefinitions
    intent: List service call task field definitions
    question: Which standard fields make up a service call task resource?
  - id: ServiceCallTaskResources_QueryUserDefinedFieldDefinitions
    intent: List service call task user-defined fields
    question: What custom user-defined fields are set up on service call task resources?
  phrasing_ops: 8
  slug: kaseya-servicecalltaskresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCallTaskResourcesChild API from Kaseya — 5 operation(s) for servicecalltaskresourceschild.
  name: Kaseya Service Call Task Resources Child API
  phrasing_intents:
  - id: ServiceCallTaskResourcesChild_Query
    intent: List resources on a service call task
    question: What resources are attached to a service call task?
  - id: ServiceCallTaskResourcesChild_CreateEntity
    intent: Add a resource line to a service call task
    question: How do I add a resource line to a service call task?
  - id: ServiceCallTaskResourcesChild_QueryItem
    intent: Get one resource line on a service call task
    question: How do I look up a single resource line on a service call task?
  - id: ServiceCallTaskResourcesChild_DeleteEntity
    intent: Remove a resource line from a service call task
    question: How do I remove a resource line from a service call task?
  - id: ServiceCallTaskResourcesChild_QueryEntityInformation
    intent: Get the resource entity definition
    question: What fields does the service call task resource entity have?
  - id: ServiceCallTaskResourcesChild_QueryFieldDefinitions
    intent: List fields of service call task resources
    question: Which fields make up a service call task resource?
  - id: ServiceCallTaskResourcesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of service call task resources
    question: What user-defined fields exist on service call task resources?
  phrasing_ops: 7
  slug: kaseya-servicecalltaskresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCallTasks API from Kaseya — 6 operation(s) for servicecalltasks.
  name: Kaseya Service Call Tasks API
  phrasing_intents:
  - id: ServiceCallTasks_UrlParameterQuery
    intent: Search service call tasks with a GET query
    question: Can I find service call tasks by a search term using a GET query?
  - id: ServiceCallTasks_Query
    intent: Search service call tasks with a POST body
    question: Can I filter service call tasks with a POST body search?
  - id: ServiceCallTasks_QueryItem
    intent: Get a service call task
    question: Can I look up one service call task by its ID?
  - id: ServiceCallTasks_UrlParameterQueryCount
    intent: Count service call tasks with a GET query
    question: How many service call tasks match a search term?
  - id: ServiceCallTasks_QueryCount
    intent: Count service call tasks
    question: How many service call tasks match a filter I send in a POST body?
  - id: ServiceCallTasks_QueryEntityInformation
    intent: Get service call task entity metadata
    question: Which fields are available on a service call task?
  - id: ServiceCallTasks_QueryFieldDefinitions
    intent: List service call task fields
    question: What fields can I query or filter on service call tasks?
  - id: ServiceCallTasks_QueryUserDefinedFieldDefinitions
    intent: List service call task user-defined fields
    question: What custom user-defined fields exist on service call tasks?
  phrasing_ops: 8
  slug: kaseya-servicecalltasks-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCallTasksChild API from Kaseya — 5 operation(s) for servicecalltaskschild.
  name: Kaseya Service Call Tasks Child API
  phrasing_intents:
  - id: ServiceCallTasksChild_Query
    intent: List tasks on a service call
    question: What tasks are on a particular service call?
  - id: ServiceCallTasksChild_CreateEntity
    intent: Add a task to a service call
    question: How do I add a task to a service call?
  - id: ServiceCallTasksChild_QueryItem
    intent: Get one task on a service call
    question: How do I read a single task on a service call?
  - id: ServiceCallTasksChild_DeleteEntity
    intent: Delete a task from a service call
    question: How do I remove a task from a service call?
  - id: ServiceCallTasksChild_QueryEntityInformation
    intent: Get the service call task entity definition
    question: What fields does a service call task record have?
  - id: ServiceCallTasksChild_QueryFieldDefinitions
    intent: List fields of service call tasks
    question: Which fields are on a service call task record?
  - id: ServiceCallTasksChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on service call tasks
    question: What user-defined fields exist on service call tasks?
  phrasing_ops: 7
  slug: kaseya-servicecalltaskschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCallTicketResources API from Kaseya — 6 operation(s) for servicecallticketresources.
  name: Kaseya Service Call Ticket Resources API
  phrasing_intents:
  - id: ServiceCallTicketResources_UrlParameterQuery
    intent: Search service call tickets with a GET query
    question: How do I search service call tickets using a URL parameter search?
  - id: ServiceCallTicketResources_Query
    intent: Search service call tickets with a POST body
    question: Can I filter service call tickets with a POST body filter?
  - id: ServiceCallTicketResources_QueryItem
    intent: Get one service call ticket
    question: How do I look up a single service call ticket by ID?
  - id: ServiceCallTicketResources_UrlParameterQueryCount
    intent: Count service call tickets with a GET query
    question: How many service call tickets match a URL parameter search?
  - id: ServiceCallTicketResources_QueryCount
    intent: Count service call tickets with a POST body
    question: Can I count service call tickets with a POST body filter?
  - id: ServiceCallTicketResources_QueryEntityInformation
    intent: Get the service call ticket entity
    question: What fields does the service call ticket entity have?
  - id: ServiceCallTicketResources_QueryFieldDefinitions
    intent: List fields on the service call ticket entity
    question: Which fields exist on the service call ticket entity?
  - id: ServiceCallTicketResources_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on service call tickets
    question: What custom user-defined fields are on service call tickets?
  phrasing_ops: 8
  slug: kaseya-servicecallticketresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCallTicketResourcesChild API from Kaseya — 5 operation(s) for servicecallticketresourceschild.
  name: Kaseya Service Call Ticket Resources Child API
  phrasing_intents:
  - id: ServiceCallTicketResourcesChild_Query
    intent: List resources on a service call ticket
    question: What resources are attached to a service call ticket?
  - id: ServiceCallTicketResourcesChild_CreateEntity
    intent: Attach a resource to a service call ticket
    question: How do I attach a file or link to a service call ticket?
  - id: ServiceCallTicketResourcesChild_QueryItem
    intent: Get one resource on a service call ticket
    question: What is the value of a specific resource on a service call ticket?
  - id: ServiceCallTicketResourcesChild_DeleteEntity
    intent: Remove a resource from a service call ticket
    question: How do I detach a resource from a service call ticket?
  - id: ServiceCallTicketResourcesChild_QueryEntityInformation
    intent: Get the resource entity definition for a ticket
    question: What fields does the resource entity on a service call ticket have?
  - id: ServiceCallTicketResourcesChild_QueryFieldDefinitions
    intent: List fields of the resource entity
    question: Which fields make up the resource entity on a service call ticket?
  - id: ServiceCallTicketResourcesChild_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions for ticket resources
    question: Which user-defined fields can be set on resources of a service call ticket?
  phrasing_ops: 7
  slug: kaseya-servicecallticketresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCallTickets API from Kaseya — 6 operation(s) for servicecalltickets.
  name: Kaseya Service Call Tickets API
  phrasing_intents:
  - id: ServiceCallTickets_UrlParameterQuery
    intent: Search service call tickets with a URL query
    question: How do I find service call tickets matching a search string in the URL query?
  - id: ServiceCallTickets_Query
    intent: Search service call tickets with a POST body
    question: Can I send a complex filter for service call tickets in a POST body?
  - id: ServiceCallTickets_QueryItem
    intent: Get one service call ticket
    question: How do I look up a single service call ticket by ID?
  - id: ServiceCallTickets_UrlParameterQueryCount
    intent: Count service call tickets with a URL query
    question: How many service call tickets match a search string in the URL query?
  - id: ServiceCallTickets_QueryCount
    intent: Count service call tickets using a POST body filter
    question: How many service call tickets match a complex filter sent in a POST body?
  - id: ServiceCallTickets_QueryEntityInformation
    intent: Get the service call ticket entity schema
    question: What fields does a service call ticket have?
  - id: ServiceCallTickets_QueryFieldDefinitions
    intent: List the fields on service call tickets
    question: Which fields are available on a service call ticket?
  - id: ServiceCallTickets_QueryUserDefinedFieldDefinitions
    intent: List user defined fields on service call tickets
    question: Which custom fields have been added to tickets?
  phrasing_ops: 8
  slug: kaseya-servicecalltickets-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceCallTicketsChild API from Kaseya — 5 operation(s) for servicecallticketschild.
  name: Kaseya Service Call Tickets Child API
  phrasing_intents:
  - id: ServiceCallTicketsChild_Query
    intent: List tickets on a service call
    question: What tickets have been logged against a service call?
  - id: ServiceCallTicketsChild_CreateEntity
    intent: Add a ticket to a service call
    question: How do I log a new ticket against a service call?
  - id: ServiceCallTicketsChild_QueryItem
    intent: Get one ticket on a service call
    question: What details are stored on a single ticket under a service call?
  - id: ServiceCallTicketsChild_DeleteEntity
    intent: Delete a ticket from a service call
    question: How do I remove a ticket from a service call?
  - id: ServiceCallTicketsChild_QueryEntityInformation
    intent: Get ticket entity details for a service call
    question: What entity information is available for tickets on a service call?
  - id: ServiceCallTicketsChild_QueryFieldDefinitions
    intent: List ticket fields for a service call
    question: Which fields can I set on tickets for a service call?
  - id: ServiceCallTicketsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined ticket fields for a service call
    question: What custom fields are defined on tickets for a service call?
  phrasing_ops: 7
  slug: kaseya-servicecallticketschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The ServiceCategories API from Kaseya — 2 operation(s) for servicecategories.
  name: Kaseya Service Categories API
  phrasing_intents:
  - id: GetServiceCategoriesLookup
    intent: List service categories
    question: What service categories are available for billing?
  - id: GetServiceSubCategoriesLookup
    intent: List subcategories of a service category
    question: What subcategories belong to a given service category?
  phrasing_ops: 2
  slug: kaseya-servicecategories-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Servicedesk API from Kaseya — 6 operation(s) for servicedesk.
  name: Kaseya Servicedesk API
  phrasing_intents:
  - id: postV2ServicedeskTicketsByTicketIdTicketresolutionGenerate
    intent: Generate a ticket resolution
    question: Can I auto-generate a resolution for a ticket?
  - id: postV2ServicedeskTicketsByTicketIdTicketresolution
    intent: Create a ticket resolution
    question: Can I create a new resolution for a ticket?
  - id: putV2ServicedeskTicketsByTicketIdTicketresolution
    intent: Replace a ticket's generated resolution
    question: How do I overwrite the auto-generated resolution of a ticket?
  - id: getV2ServicedeskTicketsByTicketIdTicketresolution
    intent: Get a ticket's generated resolution
    question: What resolution was generated for a ticket?
  - id: postV2ServicedeskTicketsByTicketIdTicketresolutionRefine
    intent: Refine a ticket's generated resolution
    question: Can I improve the auto-generated resolution of a ticket?
  - id: postV2ServicedeskTicketsByTicketIdTicketsummaryGenerate
    intent: Generate a ticket summary
    question: Can I auto-generate a summary for a ticket?
  - id: putV2ServicedeskTicketsByTicketIdTicketsummary
    intent: Replace a service desk ticket's summary
    question: How do I replace the summary text on a service desk ticket?
  - id: getV2ServicedeskTicketsByTicketIdTicketsummary
    intent: Get a service desk ticket's summary
    question: Can I read the summary for a service desk ticket by its ID?
  phrasing_ops: 9
  slug: kaseya-servicedesk-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The ServiceDeskTemplates API from Kaseya — 6 operation(s) for servicedesktemplates.
  name: Kaseya Service Desk Templates API
  phrasing_intents:
  - id: GetTicketTemplateLookups
    intent: List ticket template lookups
    question: Which ticket templates are available for creating tickets?
  - id: GetTicketTemplate
    intent: Get a ticket template
    question: How do I fetch the fields and settings of one ticket template?
  - id: GetTicketNoteTemplateLookups
    intent: List ticket note templates
    question: Which note templates can I attach to tickets?
  - id: GetTicketNoteTemplateDetailsByTicketId
    intent: Get a note template for a ticket
    question: What note template is suggested for a particular ticket?
  - id: GetTicketTimeEntryTemplateLookups
    intent: List time entry templates
    question: Which time entry templates are available for tickets?
  - id: GetTicketTimelogTemplateDetailsByTicketId
    intent: Get a time log template for a ticket
    question: What time log template is suggested for a particular ticket?
  phrasing_ops: 6
  slug: kaseya-servicedesktemplates-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceLevelAgreementResults API from Kaseya — 6 operation(s) for servicelevelagreementresults.
  name: Kaseya Service Level Agreement Results API
  phrasing_intents:
  - id: ServiceLevelAgreementResults_UrlParameterQuery
    intent: Search service level agreement results
    question: How do I find service level agreement results matching a search?
  - id: ServiceLevelAgreementResults_Query
    intent: Query service level agreement results
    question: Can I query SLA results with a filter and include fields?
  - id: ServiceLevelAgreementResults_QueryItem
    intent: Get one service level agreement result
    question: How do I read a single SLA result by ID?
  - id: ServiceLevelAgreementResults_UrlParameterQueryCount
    intent: Count service level agreement results
    question: How many service level agreement results match a search?
  - id: ServiceLevelAgreementResults_QueryCount
    intent: Count service level agreement results
    question: How many SLA results match a filter?
  - id: ServiceLevelAgreementResults_QueryEntityInformation
    intent: Get SLA results entity information
    question: What does the service level agreement results entity support?
  - id: ServiceLevelAgreementResults_QueryFieldDefinitions
    intent: Describe SLA result fields
    question: What do the fields on SLA results mean?
  - id: ServiceLevelAgreementResults_QueryUserDefinedFieldDefinitions
    intent: Describe SLA result user-defined fields
    question: What user-defined fields exist on SLA results?
  phrasing_ops: 8
  slug: kaseya-servicelevelagreementresults-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ServiceLevelAgreementResultsChild API from Kaseya — 5 operation(s) for servicelevelagreementresultschild.
  name: Kaseya Service Level Agreement Results Child API
  phrasing_intents:
  - id: ServiceLevelAgreementResultsChild_Query
    intent: List results for a service level agreement
    question: How do I see the results tracked under a service level agreement?
  - id: ServiceLevelAgreementResultsChild_QueryItem
    intent: Get one SLA result
    question: How do I look up a single result under a service level agreement?
  - id: ServiceLevelAgreementResultsChild_QueryEntityInformation
    intent: Get the SLA result entity
    question: What entity do SLA results belong to?
  - id: ServiceLevelAgreementResultsChild_QueryFieldDefinitions
    intent: List SLA result fields
    question: Which fields make up an SLA result record?
  - id: ServiceLevelAgreementResultsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined SLA result fields
    question: What user-defined fields exist on SLA result records?
  phrasing_ops: 5
  slug: kaseya-servicelevelagreementresultschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Services API from Kaseya — 7 operation(s) for services.
  name: Kaseya Services API
  phrasing_intents:
  - id: Services_UrlParameterQuery
    intent: Search services by keyword via query string
    question: How do I find services whose name contains a keyword using the GET search?
  - id: Services_Query
    intent: Search services with a POST body
    question: Can I send a complex filter to search services in a POST body?
  - id: Services_QueryItem
    intent: Get one service record
    question: How do I look up a single service by its ID?
  - id: Services_UrlParameterQueryCount
    intent: Count services matching a keyword via query string
    question: How many services match a keyword when I use the GET search?
  - id: Services_QueryCount
    intent: Count services matching a filter via POST body
    question: Can I get the total number of services matching a filter in a POST body?
  - id: Services_UpdateEntity
    intent: Replace a service record
    question: How do I fully replace an existing service record with new values?
  - id: Services_CreateEntity
    intent: Create a service record
    question: How do I add a new service to the catalog?
  - id: Services_PatchEntity
    intent: Partially update a service record
    question: Can I change just a service's description without resending the rest?
  phrasing_ops: 11
  slug: kaseya-services-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Settings API from Kaseya — 1 operation(s) for settings.
  name: Kaseya Settings API
  phrasing_intents:
  - id: GetSystemSettings
    intent: Get the BMS system settings
    question: What system settings are configured on my BMS server?
  phrasing_ops: 1
  slug: kaseya-settings-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Skills API from Kaseya — 6 operation(s) for skills.
  name: Kaseya Skills API
  phrasing_intents:
  - id: Skills_UrlParameterQuery
    intent: Search skills by name
    question: How do I find a skill by its name?
  - id: Skills_Query
    intent: Search skills with a POST body
    question: Can I send a filter in the body to search skills?
  - id: Skills_QueryItem
    intent: Get a skill by ID
    question: How do I look up one skill by its ID?
  - id: Skills_UrlParameterQueryCount
    intent: Count skills by name
    question: How many skills match a given name?
  - id: Skills_QueryCount
    intent: Count matching Skills records
    question: How many Skills records match a filter?
  - id: Skills_QueryEntityInformation
    intent: Get entity information for Skills
    question: What entity information does the Skills table provide?
  - id: Skills_QueryFieldDefinitions
    intent: Get field definitions for Skills
    question: Which fields does the Skills table have?
  - id: Skills_QueryUserDefinedFieldDefinitions
    intent: Get user defined field definitions for Skills
    question: What user defined fields are on Skills?
  phrasing_ops: 8
  slug: kaseya-skills-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The SLAs API from Kaseya — 1 operation(s) for slas.
  name: Kaseya SL As API
  phrasing_intents:
  - id: GetSLALookups
    intent: List SLA lookup values
    question: What SLA lookup values are available for service levels?
  phrasing_ops: 1
  slug: kaseya-slas-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The SoftwareAssets API from Kaseya — 1 operation(s) for softwareassets.
  name: Kaseya Software Assets API
  phrasing_intents:
  - id: GetSoftwareAssetsListSearchSelect
    intent: Search software assets
    question: Which software licenses are installed on a given account?
  phrasing_ops: 1
  slug: kaseya-softwareassets-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Statuses API from Kaseya — 1 operation(s) for statuses.
  name: Kaseya Statuses API
  phrasing_intents:
  - id: GetStatusLookups
    intent: Get status lookup values
    question: What status codes and messages are available for system statuses?
  phrasing_ops: 1
  slug: kaseya-statuses-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The SubscriptionPeriods API from Kaseya — 6 operation(s) for subscriptionperiods.
  name: Kaseya Subscription Periods API
  phrasing_intents:
  - id: SubscriptionPeriods_UrlParameterQuery
    intent: Search subscription periods by URL query
    question: How do I find subscription periods matching a search term with a URL query?
  - id: SubscriptionPeriods_Query
    intent: Search subscription periods with a POST body
    question: Can I search subscription periods with a filter in a POST body?
  - id: SubscriptionPeriods_QueryItem
    intent: Get one subscription period
    question: How do I look up a single subscription period by ID?
  - id: SubscriptionPeriods_UrlParameterQueryCount
    intent: Count subscription periods by URL query
    question: How many subscription periods match a search term in the URL?
  - id: SubscriptionPeriods_QueryCount
    intent: Count subscription periods from a POST filter
    question: How many subscription periods match a filter I send in the request body?
  - id: SubscriptionPeriods_QueryEntityInformation
    intent: Describe the subscription period entity
    question: What fields does the subscription period record have?
  - id: SubscriptionPeriods_QueryFieldDefinitions
    intent: List subscription period field definitions
    question: What are the standard fields on a subscription period?
  - id: SubscriptionPeriods_QueryUserDefinedFieldDefinitions
    intent: List subscription period user-defined fields
    question: Which user-defined fields are on subscription periods?
  phrasing_ops: 8
  slug: kaseya-subscriptionperiods-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The SubscriptionPeriodsChild API from Kaseya — 5 operation(s) for subscriptionperiodschild.
  name: Kaseya Subscription Periods Child API
  phrasing_intents:
  - id: SubscriptionPeriodsChild_Query
    intent: List periods of a subscription
    question: What billing periods are set up on a subscription?
  - id: SubscriptionPeriodsChild_QueryItem
    intent: Get one period of a subscription
    question: How do I read a single period on a subscription?
  - id: SubscriptionPeriodsChild_QueryEntityInformation
    intent: Get the periods entity definition
    question: What fields does the subscription periods entity have?
  - id: SubscriptionPeriodsChild_QueryFieldDefinitions
    intent: List fields of subscription periods
    question: Which fields can I query on a subscription's periods?
  - id: SubscriptionPeriodsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of subscription periods
    question: Which user-defined fields exist on a subscription's periods?
  phrasing_ops: 5
  slug: kaseya-subscriptionperiodschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Subscriptions API from Kaseya — 7 operation(s) for subscriptions.
  name: Kaseya Subscriptions API
  phrasing_intents:
  - id: Subscriptions_UrlParameterQuery
    intent: Search subscriptions with a GET query
    question: How do I search subscriptions by a text query using URL parameters?
  - id: Subscriptions_Query
    intent: Search subscriptions with a POST body
    question: Can I search subscriptions with a filter in the request body?
  - id: Subscriptions_QueryItem
    intent: Get one subscription
    question: How do I look up a single subscription by ID?
  - id: Subscriptions_DeleteEntity
    intent: Delete a subscription
    question: How do I delete a subscription?
  - id: Subscriptions_UrlParameterQueryCount
    intent: Count subscriptions with a GET query
    question: How many subscriptions match a search term in the URL?
  - id: Subscriptions_QueryCount
    intent: Count subscriptions with a filter body
    question: How many subscriptions are there that fit a filter I send in a POST body?
  - id: Subscriptions_UpdateEntity
    intent: Replace a subscription
    question: How do I replace a subscription's full record?
  - id: Subscriptions_CreateEntity
    intent: Create a subscription
    question: How do I create a new subscription for a vendor?
  phrasing_ops: 12
  slug: kaseya-subscriptions-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The SurveyHistory API from Kaseya — 1 operation(s) for surveyhistory.
  name: Kaseya Survey History API
  phrasing_intents:
  - id: GetSurveySettings
    intent: Get survey history settings
    question: What survey history settings are configured?
  phrasing_ops: 1
  slug: kaseya-surveyhistory-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The SurveyResults API from Kaseya — 6 operation(s) for surveyresults.
  name: Kaseya Survey Results API
  phrasing_intents:
  - id: SurveyResults_UrlParameterQuery
    intent: Search survey results with a URL query
    question: How do I search survey results by a keyword in the URL?
  - id: SurveyResults_Query
    intent: Query survey results with a POST body
    question: Can I filter survey results with a POST body query?
  - id: SurveyResults_QueryItem
    intent: Get one survey result
    question: How do I look up a single survey result by ID?
  - id: SurveyResults_UrlParameterQueryCount
    intent: Count survey results with a URL query
    question: How many survey results match a keyword in the URL?
  - id: SurveyResults_QueryCount
    intent: Count survey results using a POST filter body
    question: How many survey results match a filter I send in a POST body?
  - id: SurveyResults_QueryEntityInformation
    intent: Get the survey results entity definition
    question: What fields does the survey results entity have?
  - id: SurveyResults_QueryFieldDefinitions
    intent: List survey result field definitions
    question: Which fields can I filter survey results on?
  - id: SurveyResults_QueryUserDefinedFieldDefinitions
    intent: List user-defined survey result fields
    question: What custom fields have been added to survey results?
  phrasing_ops: 8
  slug: kaseya-surveyresults-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Surveys API from Kaseya — 6 operation(s) for surveys.
  name: Kaseya Surveys API
  phrasing_intents:
  - id: Surveys_UrlParameterQuery
    intent: Search surveys by name
    question: How do I find surveys whose name matches a keyword?
  - id: Surveys_Query
    intent: Search surveys with a POST body
    question: Can I filter surveys with a POST body and include fields?
  - id: Surveys_QueryItem
    intent: Get one survey
    question: How do I look up a single survey by ID?
  - id: Surveys_UrlParameterQueryCount
    intent: Count surveys matching a keyword
    question: How many surveys match a keyword?
  - id: Surveys_QueryCount
    intent: Count survey records
    question: How many survey responses have I collected?
  - id: Surveys_QueryEntityInformation
    intent: Get survey entity information
    question: What general information is available about the survey entity in Autotask PSA?
  - id: Surveys_QueryFieldDefinitions
    intent: List standard survey field definitions
    question: What are the standard fields defined on a survey?
  - id: Surveys_QueryUserDefinedFieldDefinitions
    intent: List user-defined survey field definitions
    question: Which user-defined fields exist on surveys?
  phrasing_ops: 8
  slug: kaseya-surveys-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TagAliases API from Kaseya — 6 operation(s) for tagaliases.
  name: Kaseya Tag Aliases API
  phrasing_intents:
  - id: TagAliases_UrlParameterQuery
    intent: Search tag aliases by name
    question: How do I find tag aliases that match a name?
  - id: TagAliases_Query
    intent: Search tag aliases with a POST body
    question: Can I search tag aliases with a filter in a POST body?
  - id: TagAliases_QueryItem
    intent: Get a tag alias by ID
    question: How do I look up one tag alias by its ID?
  - id: TagAliases_UrlParameterQueryCount
    intent: Count tag aliases by name
    question: How many tag aliases match a name?
  - id: TagAliases_QueryCount
    intent: Count tag aliases with a POST filter
    question: How many tag aliases does my PSA have in total?
  - id: TagAliases_QueryEntityInformation
    intent: Get tag alias entity information
    question: What does the tag alias entity support in the PSA?
  - id: TagAliases_QueryFieldDefinitions
    intent: List tag alias field definitions
    question: Which standard fields does a tag alias have?
  - id: TagAliases_QueryUserDefinedFieldDefinitions
    intent: List user-defined tag alias fields
    question: Which user-defined fields can I set on a tag alias?
  phrasing_ops: 8
  slug: kaseya-tagaliases-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TagAliasesChild API from Kaseya — 5 operation(s) for tagaliaseschild.
  name: Kaseya Tag Aliases Child API
  phrasing_intents:
  - id: TagAliasesChild_Query
    intent: List tag aliases for a tag
    question: What aliases are defined for a given tag?
  - id: TagAliasesChild_CreateEntity
    intent: Create a tag alias
    question: How do I create an alias for a tag?
  - id: TagAliasesChild_QueryItem
    intent: Get one tag alias
    question: What does a specific tag alias contain?
  - id: TagAliasesChild_DeleteEntity
    intent: Delete a tag alias
    question: How do I remove an alias from a tag?
  - id: TagAliasesChild_QueryEntityInformation
    intent: Get tag alias entity information
    question: What entity type do tag aliases belong to?
  - id: TagAliasesChild_QueryFieldDefinitions
    intent: List field definitions for tag aliases
    question: Which fields can I set on a tag alias?
  - id: TagAliasesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined field definitions for tag aliases
    question: Which user-defined fields can I set on a tag alias?
  phrasing_ops: 7
  slug: kaseya-tagaliaseschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Tags API from Kaseya — 7 operation(s) for tags.
  name: Kaseya Tags API
  phrasing_intents:
  - id: Tags_UrlParameterQuery
    intent: Search tags by label
    question: How do I find a tag by its label using query parameters?
  - id: Tags_Query
    intent: Query tags with a POST body
    question: Can I filter tags with a POST body query?
  - id: Tags_QueryItem
    intent: Get a tag by ID
    question: How do I look up one tag by its ID?
  - id: Tags_DeleteEntity
    intent: Delete a tag
    question: How do I delete a tag?
  - id: Tags_UrlParameterQueryCount
    intent: Count tags matching a search
    question: How many tags match a given label?
  - id: Tags_QueryCount
    intent: Count tag records matching a filter
    question: How many tag records match a particular filter body?
  - id: Tags_UpdateEntity
    intent: Replace a tag's definition
    question: How do I fully replace a tag's label and group?
  - id: Tags_CreateEntity
    intent: Create a tag
    question: How do I create a new tag for grouping records?
  phrasing_ops: 12
  slug: kaseya-tags-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskAttachmentsChild API from Kaseya — 2 operation(s) for taskattachmentschild.
  name: Kaseya Task Attachments Child API
  phrasing_intents:
  - id: TaskAttachmentsChild_Query
    intent: List attachments on a task
    question: What files have been attached to a task?
  - id: TaskAttachmentsChild_CreateEntity
    intent: Attach a file to a task
    question: How do I attach a file to a task?
  - id: TaskAttachmentsChild_QueryItem
    intent: Get one task attachment
    question: Can I fetch a single file attached to a task?
  - id: TaskAttachmentsChild_DeleteEntity
    intent: Remove an attachment from a task
    question: How do I remove a file from a task?
  phrasing_ops: 4
  slug: kaseya-taskattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskNoteAttachments API from Kaseya — 5 operation(s) for tasknoteattachments.
  name: Kaseya Task Note Attachments API
  phrasing_intents:
  - id: TaskNoteAttachments_QueryEntityInformation
    intent: Get task note attachment entity information
    question: What entity information is available for task note attachments?
  - id: TaskNoteAttachments_QueryFieldDefinitions
    intent: List task note attachment field definitions
    question: Which fields are defined on a task note attachment?
  - id: TaskNoteAttachments_UrlParameterQuery
    intent: Search task note attachments by text
    question: How do I find task note attachments that mention a keyword?
  - id: TaskNoteAttachments_Query
    intent: Search task note attachments with a body
    question: Can I filter task note attachments with a JSON body?
  - id: TaskNoteAttachments_QueryItem
    intent: Get a task note attachment
    question: How do I fetch one task note attachment by ID?
  - id: TaskNoteAttachments_UrlParameterQueryCount
    intent: Count task note attachments by text
    question: How many task note attachments mention a keyword?
  - id: TaskNoteAttachments_QueryCount
    intent: Count task note attachments with a JSON filter
    question: How many task note attachments match a JSON filter body?
  phrasing_ops: 7
  slug: kaseya-tasknoteattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskNoteAttachmentsChild API from Kaseya — 2 operation(s) for tasknoteattachmentschild.
  name: Kaseya Task Note Attachments Child API
  phrasing_intents:
  - id: TaskNoteAttachmentsChild_Query
    intent: List attachments on a task note
    question: Which files are attached to a task note?
  - id: TaskNoteAttachmentsChild_CreateEntity
    intent: Attach a file to a task note
    question: How do I attach a file to a task note?
  - id: TaskNoteAttachmentsChild_QueryItem
    intent: Get one attachment on a task note
    question: What are the details of a specific file attached to a task note?
  - id: TaskNoteAttachmentsChild_DeleteEntity
    intent: Remove an attachment from a task note
    question: How do I remove a file from a task note?
  phrasing_ops: 4
  slug: kaseya-tasknoteattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskNotes API from Kaseya — 7 operation(s) for tasknotes.
  name: Kaseya Task Notes API
  phrasing_intents:
  - id: TaskNotes_UrlParameterQuery
    intent: Search task notes by text
    question: How do I search task notes for a keyword?
  - id: TaskNotes_Query
    intent: Query task notes with a filter
    question: Can I query task notes with a filter?
  - id: TaskNotes_QueryItem
    intent: Get a task note
    question: How do I read one task note?
  - id: TaskNotes_UrlParameterQueryCount
    intent: Count task notes matching text
    question: How many task notes match a keyword?
  - id: TaskNotes_QueryCount
    intent: Count task notes matching a filter
    question: How many task notes satisfy a structured filter condition?
  - id: TaskNotes_UpdateEntity
    intent: Replace a task note
    question: How do I overwrite a task note's fields?
  - id: TaskNotes_CreateEntity
    intent: Create a task note
    question: How do I add a note to a task?
  - id: TaskNotes_PatchEntity
    intent: Update a task note
    question: Can I change just the description of a task note?
  phrasing_ops: 11
  slug: kaseya-tasknotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskNotesChild API from Kaseya — 5 operation(s) for tasknoteschild.
  name: Kaseya Task Notes Child API
  phrasing_intents:
  - id: TaskNotesChild_Query
    intent: List notes on a task
    question: What notes have been added to a task?
  - id: TaskNotesChild_UpdateEntity
    intent: Replace a task note
    question: How do I overwrite a task note with a new description?
  - id: TaskNotesChild_CreateEntity
    intent: Add a note to a task
    question: How do I add a note to a task?
  - id: TaskNotesChild_PatchEntity
    intent: Edit a task note
    question: How do I change just the title of a task note?
  - id: TaskNotesChild_QueryItem
    intent: Get one task note
    question: What does a specific task note say?
  - id: TaskNotesChild_QueryEntityInformation
    intent: Get task note metadata
    question: What fields does a task note have?
  - id: TaskNotesChild_QueryFieldDefinitions
    intent: List task note fields
    question: Which fields can I set on a task note?
  - id: TaskNotesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined task note fields
    question: What custom fields are defined on task notes?
  phrasing_ops: 8
  slug: kaseya-tasknoteschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskPredecessors API from Kaseya — 6 operation(s) for taskpredecessors.
  name: Kaseya Task Predecessors API
  phrasing_intents:
  - id: TaskPredecessors_UrlParameterQuery
    intent: Search task predecessors by text
    question: Which tasks depend on a given task?
  - id: TaskPredecessors_Query
    intent: Query task predecessors with a body filter
    question: How do I filter task predecessors with a POST body?
  - id: TaskPredecessors_QueryItem
    intent: Get one task predecessor
    question: What does a single task predecessor record contain?
  - id: TaskPredecessors_UrlParameterQueryCount
    intent: Count task predecessors by text
    question: How many task predecessors match a search?
  - id: TaskPredecessors_QueryCount
    intent: Count task predecessors using a filter body
    question: How many task predecessor records fit a filter I define in the request body?
  - id: TaskPredecessors_QueryEntityInformation
    intent: Get task predecessor entity metadata
    question: What general entity information is available for task predecessors?
  - id: TaskPredecessors_QueryFieldDefinitions
    intent: List task predecessor field definitions
    question: What standard fields does the task predecessor entity define?
  - id: TaskPredecessors_QueryUserDefinedFieldDefinitions
    intent: List user-defined task predecessor fields
    question: Which user-defined fields exist on task predecessors?
  phrasing_ops: 8
  slug: kaseya-taskpredecessors-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskPredecessorsChild API from Kaseya — 5 operation(s) for taskpredecessorschild.
  name: Kaseya Task Predecessors Child API
  phrasing_intents:
  - id: TaskPredecessorsChild_Query
    intent: List predecessor tasks for a task
    question: Which tasks must be completed before a given task starts?
  - id: TaskPredecessorsChild_UpdateEntity
    intent: Replace a predecessor task link
    question: How do I change which task a task depends on?
  - id: TaskPredecessorsChild_CreateEntity
    intent: Add a predecessor task link
    question: How do I make one task depend on another?
  - id: TaskPredecessorsChild_PatchEntity
    intent: Change a predecessor task link
    question: Can I change the lag on an existing predecessor link?
  - id: TaskPredecessorsChild_QueryItem
    intent: Get one predecessor task link
    question: What predecessor task and lag does a specific predecessor link have?
  - id: TaskPredecessorsChild_DeleteEntity
    intent: Remove a predecessor task link
    question: How do I unlink a predecessor task from a task?
  - id: TaskPredecessorsChild_QueryEntityInformation
    intent: Get predecessor task entity info
    question: What fields does the predecessor task entity have?
  - id: TaskPredecessorsChild_QueryFieldDefinitions
    intent: List predecessor task fields
    question: Which fields can I set on a predecessor task link?
  phrasing_ops: 9
  slug: kaseya-taskpredecessorschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Tasks API from Kaseya — 9 operation(s) for tasks.
  name: Kaseya Tasks API
  phrasing_intents:
  - id: Tasks_UrlParameterQuery
    intent: Search tasks with a GET query
    question: Can I search tasks by a keyword using a simple GET query?
  - id: Tasks_Query
    intent: Search tasks with a POST body
    question: Can I POST a filter to search tasks in the v1.0 API?
  - id: Tasks_QueryItem
    intent: Get one task by ID
    question: Can I fetch a single task by its ID?
  - id: Tasks_UrlParameterQueryCount
    intent: Count tasks matching a GET query
    question: How many tasks match a keyword in the GET query?
  - id: Tasks_QueryCount
    intent: Count tasks matching a filter
    question: How many tasks match a given filter?
  - id: Tasks_QueryEntityInformation
    intent: Get task entity information and capabilities
    question: What general information does Kaseya expose about the task entity itself?
  - id: Tasks_QueryFieldDefinitions
    intent: List the standard task field definitions
    question: Which standard fields are defined on tasks?
  - id: Tasks_QueryUserDefinedFieldDefinitions
    intent: List user-defined task field definitions
    question: What user-defined fields are available on tasks?
  phrasing_ops: 11
  slug: kaseya-tasks-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TasksChild API from Kaseya — 5 operation(s) for taskschild.
  name: Kaseya Tasks Child API
  phrasing_intents:
  - id: TasksChild_Query
    intent: List tasks in a project
    question: What tasks are assigned to a project?
  - id: TasksChild_UpdateEntity
    intent: Replace a project task
    question: How do I replace a task in a project?
  - id: TasksChild_CreateEntity
    intent: Add a task to a project
    question: How do I add a new task to a project?
  - id: TasksChild_PatchEntity
    intent: Update fields of a project task
    question: How do I change just the hours on a task?
  - id: TasksChild_QueryItem
    intent: Get one project task
    question: What are the details of a single task in a project?
  - id: TasksChild_QueryEntityInformation
    intent: Get task entity information
    question: What fields does a task have?
  - id: TasksChild_QueryFieldDefinitions
    intent: List task field definitions
    question: Which fields can a task have?
  - id: TasksChild_QueryUserDefinedFieldDefinitions
    intent: List task user-defined field definitions
    question: What user-defined fields exist on project tasks?
  phrasing_ops: 8
  slug: kaseya-taskschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskSecondaryResources API from Kaseya — 6 operation(s) for tasksecondaryresources.
  name: Kaseya Task Secondary Resources API
  phrasing_intents:
  - id: TaskSecondaryResources_UrlParameterQuery
    intent: Search task secondary resources by URL query
    question: Can I search task secondary resources with a simple URL query?
  - id: TaskSecondaryResources_Query
    intent: Search task secondary resources with a POST body
    question: Can I filter task secondary resources with a POST body?
  - id: TaskSecondaryResources_QueryItem
    intent: Get one task secondary resource
    question: Can I fetch a single task secondary resource by ID?
  - id: TaskSecondaryResources_UrlParameterQueryCount
    intent: Count task secondary resources by URL query
    question: How many task secondary resources match a URL query?
  - id: TaskSecondaryResources_QueryCount
    intent: Count tasks assigned to secondary resources
    question: How many tasks are assigned to secondary resources?
  - id: TaskSecondaryResources_QueryEntityInformation
    intent: Get task secondary resource entity information
    question: What general entity information is available for task secondary resources in Autotask?
  - id: TaskSecondaryResources_QueryFieldDefinitions
    intent: List standard field definitions for task secondary resources
    question: Which standard fields are defined for task secondary resources?
  - id: TaskSecondaryResources_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on task secondary resources
    question: What custom fields have been added to task secondary resources?
  phrasing_ops: 8
  slug: kaseya-tasksecondaryresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TaskSecondaryResourcesChild API from Kaseya — 5 operation(s) for tasksecondaryresourceschild.
  name: Kaseya Task Secondary Resources Child API
  phrasing_intents:
  - id: TaskSecondaryResourcesChild_Query
    intent: List secondary resources on a task
    question: Which secondary resources are attached to a task?
  - id: TaskSecondaryResourcesChild_CreateEntity
    intent: Add a secondary resource to a task
    question: How do I attach a resource to a task?
  - id: TaskSecondaryResourcesChild_QueryItem
    intent: Get one secondary resource on a task
    question: Can I fetch a single resource attached to a task?
  - id: TaskSecondaryResourcesChild_DeleteEntity
    intent: Remove a secondary resource from a task
    question: How do I detach a resource from a task?
  - id: TaskSecondaryResourcesChild_QueryEntityInformation
    intent: Get the secondary resource entity definition
    question: What fields does the secondary resource entity have?
  - id: TaskSecondaryResourcesChild_QueryFieldDefinitions
    intent: List secondary resource fields
    question: Which fields can I set on a secondary resource?
  - id: TaskSecondaryResourcesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on secondary resources
    question: What user-defined fields exist on secondary resources?
  phrasing_ops: 7
  slug: kaseya-tasksecondaryresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Taxes API from Kaseya — 7 operation(s) for taxes.
  name: Kaseya Taxes API
  phrasing_intents:
  - id: Taxes_UrlParameterQuery
    intent: Search tax rates by name
    question: How do I find a tax rate by its name?
  - id: Taxes_Query
    intent: Query tax rates with a filter
    question: Can I filter tax rates by region or category?
  - id: Taxes_QueryItem
    intent: Get a tax rate
    question: What rate and region does a specific tax rate have?
  - id: Taxes_UrlParameterQueryCount
    intent: Count tax rates by name
    question: How many tax rates match a name?
  - id: Taxes_QueryCount
    intent: Count tax rates matching a filter
    question: How many tax rates match a filter?
  - id: Taxes_UpdateEntity
    intent: Replace a tax rate
    question: How do I change the rate or region of an existing tax rate?
  - id: Taxes_CreateEntity
    intent: Create a tax rate
    question: How do I add a new tax rate?
  - id: Taxes_PatchEntity
    intent: Change part of a tax rate
    question: Can I change just the rate of an existing tax rate?
  phrasing_ops: 11
  slug: kaseya-taxes-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The TenantLookups API from Kaseya — 1 operation(s) for tenantlookups.
  name: Kaseya Tenant Lookups API
  phrasing_intents:
  - id: GetTenantLookups
    intent: Look up values in a tenant lookup table
    question: What values are in a tenant lookup table?
  - id: CreateTenantLookup
    intent: Add an entry to a tenant lookup table
    question: How do I add a new value to a tenant lookup table?
  phrasing_ops: 2
  slug: kaseya-tenantlookups-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ThresholdApiIntegration API from Kaseya — 1 operation(s) for thresholdapiintegration.
  name: Kaseya Threshold API Integration API
  phrasing_intents:
  - id: ThresholdApiIntegration_QueryThresholdInformation
    intent: Get threshold information for integration
    question: How do I pull threshold information for an integration?
  phrasing_ops: 1
  slug: kaseya-thresholdapiintegration-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketAdditionalConfigurationItems API from Kaseya — 6 operation(s) for ticketadditionalconfigurationitems.
  name: Kaseya Ticket Additional Configuration Items API
  phrasing_intents:
  - id: TicketAdditionalConfigurationItems_UrlParameterQuery
    intent: Search ticket additional configuration items by name
    question: How do I find ticket additional configuration items by name with a simple URL search?
  - id: TicketAdditionalConfigurationItems_Query
    intent: Query ticket additional configuration items
    question: Which custom configuration items can be attached to tickets?
  - id: TicketAdditionalConfigurationItems_QueryItem
    intent: Get one ticket additional configuration item
    question: How do I look up a single ticket configuration item by ID?
  - id: TicketAdditionalConfigurationItems_UrlParameterQueryCount
    intent: Count ticket additional configuration items by name
    question: How many ticket additional configuration items match a search term?
  - id: TicketAdditionalConfigurationItems_QueryCount
    intent: Count ticket additional configuration items by filter
    question: How many ticket additional configuration item records match a JSON filter body?
  - id: TicketAdditionalConfigurationItems_QueryEntityInformation
    intent: Get ticket additional config item entity information
    question: What entity information does the ticket additional configuration items entity expose?
  - id: TicketAdditionalConfigurationItems_QueryFieldDefinitions
    intent: List field definitions of ticket additional config items
    question: What fields are defined on ticket additional configuration items?
  - id: TicketAdditionalConfigurationItems_QueryUserDefinedFieldDefinitions
    intent: List user defined field definitions for ticket config items
    question: Which user defined fields exist on ticket additional configuration items?
  phrasing_ops: 8
  slug: kaseya-ticketadditionalconfigurationitems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketAdditionalConfigurationItemsChild API from Kaseya — 5 operation(s) for ticketadditionalconfigurationitemschild.
  name: Kaseya Ticket Additional Configuration Items Child API
  phrasing_intents:
  - id: TicketAdditionalConfigurationItemsChild_Query
    intent: List a ticket's additional configuration items
    question: What additional configuration items are attached to a ticket?
  - id: TicketAdditionalConfigurationItemsChild_CreateEntity
    intent: Add a configuration item to a ticket
    question: How do I add a configuration item to a ticket?
  - id: TicketAdditionalConfigurationItemsChild_QueryItem
    intent: Get one ticket configuration item
    question: What configuration item is attached to a ticket by its ID?
  - id: TicketAdditionalConfigurationItemsChild_DeleteEntity
    intent: Remove a configuration item from a ticket
    question: How do I remove a configuration item from a ticket?
  - id: TicketAdditionalConfigurationItemsChild_QueryEntityInformation
    intent: Get the configuration items entity definition
    question: What fields does the ticket configuration items entity have?
  - id: TicketAdditionalConfigurationItemsChild_QueryFieldDefinitions
    intent: Get field definitions for a ticket's additional config items
    question: Which fields can I set on a ticket's additional configuration items?
  - id: TicketAdditionalConfigurationItemsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of ticket configuration items
    question: What user-defined fields exist on a ticket's configuration items?
  phrasing_ops: 7
  slug: kaseya-ticketadditionalconfigurationitemschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketAdditionalContacts API from Kaseya — 6 operation(s) for ticketadditionalcontacts.
  name: Kaseya Ticket Additional Contacts API
  phrasing_intents:
  - id: TicketAdditionalContacts_UrlParameterQuery
    intent: Search ticket additional contacts with a GET query
    question: How do I find ticket additional contacts matching a search term with a URL parameter?
  - id: TicketAdditionalContacts_Query
    intent: Search ticket additional contacts with a POST body
    question: Can I search ticket additional contacts with a POST body filter?
  - id: TicketAdditionalContacts_QueryItem
    intent: Get one ticket additional contact
    question: How do I look up a single ticket additional contact by ID?
  - id: TicketAdditionalContacts_UrlParameterQueryCount
    intent: Count ticket additional contacts with a GET query
    question: How many ticket additional contacts match a search term?
  - id: TicketAdditionalContacts_QueryCount
    intent: Count ticket additional contact records
    question: How many additional contacts have been added to tickets?
  - id: TicketAdditionalContacts_QueryEntityInformation
    intent: Get ticket additional contact entity metadata
    question: What fields does the ticket additional contacts entity have?
  - id: TicketAdditionalContacts_QueryFieldDefinitions
    intent: List the fields of ticket additional contacts
    question: Which standard fields make up a ticket additional contact record?
  - id: TicketAdditionalContacts_QueryUserDefinedFieldDefinitions
    intent: List custom fields on ticket additional contacts
    question: What custom fields have been defined for additional contacts on tickets?
  phrasing_ops: 8
  slug: kaseya-ticketadditionalcontacts-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketAdditionalContactsChild API from Kaseya — 5 operation(s) for ticketadditionalcontactschild.
  name: Kaseya Ticket Additional Contacts Child API
  phrasing_intents:
  - id: TicketAdditionalContactsChild_Query
    intent: List additional contacts on a ticket
    question: Who are the extra contacts added to a ticket?
  - id: TicketAdditionalContactsChild_CreateEntity
    intent: Add an additional contact to a ticket
    question: How do I add a contact to a ticket's additional contacts?
  - id: TicketAdditionalContactsChild_QueryItem
    intent: Get one additional contact on a ticket
    question: What contact is stored at a specific additional contact ID on a ticket?
  - id: TicketAdditionalContactsChild_DeleteEntity
    intent: Remove an additional contact from a ticket
    question: How do I remove a contact from a ticket's additional contacts?
  - id: TicketAdditionalContactsChild_QueryEntityInformation
    intent: Get the additional contacts entity definition
    question: What fields does the additional contacts entity on a ticket have?
  - id: TicketAdditionalContactsChild_QueryFieldDefinitions
    intent: List fields of the additional contacts entity
    question: Which fields make up the additional contacts entity on a ticket?
  - id: TicketAdditionalContactsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of the additional contacts entity
    question: What user-defined fields exist on the additional contacts entity of a ticket?
  phrasing_ops: 7
  slug: kaseya-ticketadditionalcontactschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketAttachmentsChild API from Kaseya — 2 operation(s) for ticketattachmentschild.
  name: Kaseya Ticket Attachments Child API
  phrasing_intents:
  - id: TicketAttachmentsChild_Query
    intent: List attachments on a ticket
    question: What files are attached to a ticket?
  - id: TicketAttachmentsChild_CreateEntity
    intent: Attach a file to a ticket
    question: How do I attach a file to a ticket?
  - id: TicketAttachmentsChild_QueryItem
    intent: Get one ticket attachment
    question: How do I fetch a single attachment on a ticket?
  - id: TicketAttachmentsChild_DeleteEntity
    intent: Delete a ticket attachment
    question: How do I remove an attachment from a ticket?
  phrasing_ops: 4
  slug: kaseya-ticketattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketCategories API from Kaseya — 7 operation(s) for ticketcategories.
  name: Kaseya Ticket Categories API
  phrasing_intents:
  - id: TicketCategories_UrlParameterQuery
    intent: Search ticket categories by name
    question: How do I find ticket categories whose name matches a keyword?
  - id: TicketCategories_Query
    intent: Search ticket categories with a POST body
    question: Can I filter ticket categories with a POST body query?
  - id: TicketCategories_QueryItem
    intent: Get one ticket category
    question: What are the details of a single ticket category?
  - id: TicketCategories_UrlParameterQueryCount
    intent: Count ticket categories matching a keyword
    question: How many ticket categories match a keyword?
  - id: TicketCategories_QueryCount
    intent: Count ticket categories using a POST filter
    question: What's the total number of ticket categories that fit a JSON filter?
  - id: TicketCategories_UpdateEntity
    intent: Replace a ticket category
    question: How do I rename a ticket category or change its color?
  - id: TicketCategories_PatchEntity
    intent: Partially update a ticket category
    question: Can I change just the nickname of a ticket category?
  - id: TicketCategories_QueryEntityInformation
    intent: Get ticket categories entity description
    question: What does the ticket categories entity look like?
  phrasing_ops: 10
  slug: kaseya-ticketcategories-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketCategoryFieldDefaults API from Kaseya — 6 operation(s) for ticketcategoryfielddefaults.
  name: Kaseya Ticket Category Field Defaults API
  phrasing_intents:
  - id: TicketCategoryFieldDefaults_UrlParameterQuery
    intent: Search ticket category field defaults by name
    question: How do I find ticket category field defaults by name?
  - id: TicketCategoryFieldDefaults_Query
    intent: Search ticket category field defaults with a POST body
    question: Can I filter ticket category field defaults with a POST body?
  - id: TicketCategoryFieldDefaults_QueryItem
    intent: Get one ticket category field default
    question: How do I look up a single ticket category field default by ID?
  - id: TicketCategoryFieldDefaults_UrlParameterQueryCount
    intent: Count ticket category field defaults by name
    question: How many ticket category field defaults exist for a name?
  - id: TicketCategoryFieldDefaults_QueryCount
    intent: Count ticket category field defaults with a POST body
    question: Can I count ticket category field defaults with a POST body?
  - id: TicketCategoryFieldDefaults_QueryEntityInformation
    intent: Get ticket category field default information
    question: What ticket category field defaults are available for new tickets?
  - id: TicketCategoryFieldDefaults_QueryFieldDefinitions
    intent: List ticket category field definitions
    question: Which fields are shown by default when a ticket is created in each category?
  - id: TicketCategoryFieldDefaults_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions for ticket categories
    question: What custom fields exist for each ticket category?
  phrasing_ops: 8
  slug: kaseya-ticketcategoryfielddefaults-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketCategoryFieldDefaultsChild API from Kaseya — 5 operation(s) for ticketcategoryfielddefaultschild.
  name: Kaseya Ticket Category Field Defaults Child API
  phrasing_intents:
  - id: TicketCategoryFieldDefaultsChild_Query
    intent: List default field values for a ticket category
    question: What default values are set for fields in a ticket category?
  - id: TicketCategoryFieldDefaultsChild_QueryItem
    intent: Get one default field value for a ticket category
    question: What is the default value of a specific field in a ticket category?
  - id: TicketCategoryFieldDefaultsChild_QueryEntityInformation
    intent: Get the entity for a ticket category's field defaults
    question: Which entity do the field defaults in a ticket category apply to?
  - id: TicketCategoryFieldDefaultsChild_QueryFieldDefinitions
    intent: List field definitions for a ticket category
    question: Which fields are defined for a ticket category's defaults?
  - id: TicketCategoryFieldDefaultsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined field definitions for a ticket category
    question: Which user-defined fields are defined for a ticket category?
  phrasing_ops: 5
  slug: kaseya-ticketcategoryfielddefaultschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketChangeRequestApprovals API from Kaseya — 6 operation(s) for ticketchangerequestapprovals.
  name: Kaseya Ticket Change Request Approvals API
  phrasing_intents:
  - id: TicketChangeRequestApprovals_UrlParameterQuery
    intent: Search open ticket change requests
    question: Which open ticket change requests need my approval?
  - id: TicketChangeRequestApprovals_Query
    intent: Search ticket change requests with a POST body
    question: Can I filter change requests with a POST body?
  - id: TicketChangeRequestApprovals_QueryItem
    intent: Get one ticket change request
    question: What are the details of a single change request?
  - id: TicketChangeRequestApprovals_UrlParameterQueryCount
    intent: Count open ticket change requests
    question: How many open change requests are waiting for me?
  - id: TicketChangeRequestApprovals_QueryCount
    intent: Count ticket change approval requests
    question: How many ticket change requests need approval?
  - id: TicketChangeRequestApprovals_QueryEntityInformation
    intent: Get ticket change approval entity info
    question: What does the ticket change request approval entity support in general?
  - id: TicketChangeRequestApprovals_QueryFieldDefinitions
    intent: List fields of a ticket change approval
    question: What fields does a ticket change request approval contain?
  - id: TicketChangeRequestApprovals_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on change approvals
    question: Which user-defined fields exist on ticket change request approvals?
  phrasing_ops: 8
  slug: kaseya-ticketchangerequestapprovals-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketChangeRequestApprovalsChild API from Kaseya — 5 operation(s) for ticketchangerequestapprovalschild.
  name: Kaseya Ticket Change Request Approvals Child API
  phrasing_intents:
  - id: TicketChangeRequestApprovalsChild_Query
    intent: List change request approvals on a ticket
    question: What approvals have been recorded for a ticket change request?
  - id: TicketChangeRequestApprovalsChild_CreateEntity
    intent: Record an approval on a ticket change request
    question: How do I approve or reject a change request on a ticket?
  - id: TicketChangeRequestApprovalsChild_QueryItem
    intent: Get one ticket change request approval
    question: What did a specific change request approval on a ticket say?
  - id: TicketChangeRequestApprovalsChild_DeleteEntity
    intent: Delete a ticket change request approval
    question: Can I remove an approval from a ticket change request?
  - id: TicketChangeRequestApprovalsChild_QueryEntityInformation
    intent: Get the change request approval entity definition
    question: What fields does a ticket change request approval record have?
  - id: TicketChangeRequestApprovalsChild_QueryFieldDefinitions
    intent: List change request approval fields
    question: Which fields can I set on a ticket change request approval?
  - id: TicketChangeRequestApprovalsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on change request approvals
    question: What custom fields exist on ticket change request approval records?
  phrasing_ops: 7
  slug: kaseya-ticketchangerequestapprovalschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketCharges API from Kaseya — 6 operation(s) for ticketcharges.
  name: Kaseya Ticket Charges API
  phrasing_intents:
  - id: TicketCharges_UrlParameterQuery
    intent: Search ticket charges by text
    question: How do I find ticket charges that mention a word?
  - id: TicketCharges_Query
    intent: Search ticket charges with a POST body
    question: Can I search ticket charges with a filter in a POST body?
  - id: TicketCharges_QueryItem
    intent: Get a ticket charge
    question: How do I look up one ticket charge by ID?
  - id: TicketCharges_UrlParameterQueryCount
    intent: Count ticket charges by text
    question: How many ticket charges match a search term?
  - id: TicketCharges_QueryCount
    intent: Count ticket charges with a POST body
    question: Can I count ticket charges using a filter in a POST body?
  - id: TicketCharges_QueryEntityInformation
    intent: Get ticket charges entity metadata
    question: What ticket charge fields and relationships does the ticket charges entity support?
  - id: TicketCharges_QueryFieldDefinitions
    intent: List fields of the ticket charges entity
    question: What field names and types does ticket charges data use?
  - id: TicketCharges_QueryUserDefinedFieldDefinitions
    intent: List user defined fields on ticket charges
    question: What user defined fields exist on ticket charges?
  phrasing_ops: 8
  slug: kaseya-ticketcharges-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketChargesChild API from Kaseya — 5 operation(s) for ticketchargeschild.
  name: Kaseya Ticket Charges Child API
  phrasing_intents:
  - id: TicketChargesChild_Query
    intent: List charges on a ticket
    question: What charges have been added to a ticket?
  - id: TicketChargesChild_UpdateEntity
    intent: Replace a ticket charge
    question: How do I overwrite a charge line on a ticket?
  - id: TicketChargesChild_CreateEntity
    intent: Add a charge to a ticket
    question: How do I add a new line item to a service ticket?
  - id: TicketChargesChild_PatchEntity
    intent: Change a ticket charge
    question: Can I change just the quantity or notes on a ticket charge?
  - id: TicketChargesChild_QueryItem
    intent: Get one ticket charge
    question: What amount and billing code is on a specific ticket charge?
  - id: TicketChargesChild_DeleteEntity
    intent: Remove a ticket charge
    question: How do I remove a line item from a ticket?
  - id: TicketChargesChild_QueryEntityInformation
    intent: Get ticket charge field details
    question: Which fields can I set on a ticket charge?
  - id: TicketChargesChild_QueryFieldDefinitions
    intent: List ticket charge fields
    question: What field names and types does a ticket charge have?
  phrasing_ops: 9
  slug: kaseya-ticketchargeschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketChecklistItems API from Kaseya — 6 operation(s) for ticketchecklistitems.
  name: Kaseya Ticket Checklist Items API
  phrasing_intents:
  - id: TicketChecklistItems_UrlParameterQuery
    intent: Search ticket checklist items with a GET query
    question: How do I search ticket checklist items by keyword with a GET request?
  - id: TicketChecklistItems_Query
    intent: Search ticket checklist items with a POST body
    question: Can I search ticket checklist items with a POST body filter?
  - id: TicketChecklistItems_QueryItem
    intent: Get one ticket checklist item
    question: How do I fetch a single ticket checklist item by ID?
  - id: TicketChecklistItems_UrlParameterQueryCount
    intent: Count ticket checklist items with a GET query
    question: How many ticket checklist items match a keyword search?
  - id: TicketChecklistItems_QueryCount
    intent: Count ticket checklist items
    question: How many ticket checklist items match a filter?
  - id: TicketChecklistItems_QueryEntityInformation
    intent: Get ticket checklist item entity info
    question: What is the entity type and name of ticket checklist items?
  - id: TicketChecklistItems_QueryFieldDefinitions
    intent: List ticket checklist item fields
    question: What fields make up a ticket checklist item?
  - id: TicketChecklistItems_QueryUserDefinedFieldDefinitions
    intent: List user defined fields of checklist items
    question: Which user defined fields are on ticket checklist items?
  phrasing_ops: 8
  slug: kaseya-ticketchecklistitems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketChecklistItemsChild API from Kaseya — 5 operation(s) for ticketchecklistitemschild.
  name: Kaseya Ticket Checklist Items Child API
  phrasing_intents:
  - id: TicketChecklistItemsChild_Query
    intent: List a ticket's checklist items
    question: What tasks are on a technician's checklist for a ticket?
  - id: TicketChecklistItemsChild_UpdateEntity
    intent: Replace a ticket checklist item
    question: How do I mark a checklist item on a ticket complete?
  - id: TicketChecklistItemsChild_CreateEntity
    intent: Add a checklist item to a ticket
    question: How do I add a new task to a technician's checklist?
  - id: TicketChecklistItemsChild_PatchEntity
    intent: Update a ticket checklist item
    question: Can I mark a single checklist item on a ticket as complete without replacing it?
  - id: TicketChecklistItemsChild_QueryItem
    intent: Get one ticket checklist item
    question: What are the details of a specific checklist item on a ticket?
  - id: TicketChecklistItemsChild_DeleteEntity
    intent: Remove a checklist item from a ticket
    question: How do I remove a task from a technician's checklist?
  - id: TicketChecklistItemsChild_QueryEntityInformation
    intent: Get ticket checklist item metadata
    question: What does the checklist item entity look like on a ticket?
  - id: TicketChecklistItemsChild_QueryFieldDefinitions
    intent: List fields of ticket checklist items
    question: Which fields can I set on a ticket checklist item?
  phrasing_ops: 9
  slug: kaseya-ticketchecklistitemschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketChecklistLibraries API from Kaseya — 4 operation(s) for ticketchecklistlibraries.
  name: Kaseya Ticket Checklist Libraries API
  phrasing_intents:
  - id: TicketChecklistLibraries_CreateEntity
    intent: Create a ticket checklist library
    question: How do I create a reusable checklist library for tickets?
  - id: TicketChecklistLibraries_QueryEntityInformation
    intent: Get ticket checklist library entity info
    question: What fields can I set on a ticket checklist library?
  - id: TicketChecklistLibraries_QueryFieldDefinitions
    intent: List fields in ticket checklist libraries
    question: Which fields make up the ticket checklist library?
  - id: TicketChecklistLibraries_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields in checklist libraries
    question: Which custom fields exist on ticket checklist libraries?
  phrasing_ops: 4
  slug: kaseya-ticketchecklistlibraries-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketChecklistLibrariesChild API from Kaseya — 4 operation(s) for ticketchecklistlibrarieschild.
  name: Kaseya Ticket Checklist Libraries Child API
  phrasing_intents:
  - id: TicketChecklistLibrariesChild_CreateEntity
    intent: Add a checklist library to a ticket
    question: How do I attach a checklist library to an existing ticket?
  - id: TicketChecklistLibrariesChild_QueryEntityInformation
    intent: Get checklist library info for a ticket
    question: What checklist libraries are attached to a ticket?
  - id: TicketChecklistLibrariesChild_QueryFieldDefinitions
    intent: List fields of a ticket's checklist libraries
    question: Which fields does a ticket's checklist library record have?
  - id: TicketChecklistLibrariesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of a ticket's checklist libraries
    question: Which user-defined fields exist on a ticket's checklist libraries?
  phrasing_ops: 4
  slug: kaseya-ticketchecklistlibrarieschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketHistory API from Kaseya — 6 operation(s) for tickethistory.
  name: Kaseya Ticket History API
  phrasing_intents:
  - id: TicketHistory_UrlParameterQuery
    intent: Search ticket history by text
    question: How do I search ticket history for a keyword?
  - id: TicketHistory_Query
    intent: Search ticket history with a POST body
    question: Can I search ticket history with a filter and include fields in a POST body?
  - id: TicketHistory_QueryItem
    intent: Get one ticket history record
    question: How do I look up a single ticket history record?
  - id: TicketHistory_UrlParameterQueryCount
    intent: Count ticket history records matching text
    question: How many tickets match a text search in history?
  - id: TicketHistory_QueryCount
    intent: Count ticket history records by filter
    question: What's the number of history tickets that meet my filter conditions?
  - id: TicketHistory_QueryEntityInformation
    intent: Get ticket history entity information
    question: What does the ticket history entity support in general?
  - id: TicketHistory_QueryFieldDefinitions
    intent: List ticket history field definitions
    question: What fields make up a ticket history record?
  - id: TicketHistory_QueryUserDefinedFieldDefinitions
    intent: List user-defined ticket history fields
    question: Which user-defined fields exist on the ticket history entity?
  phrasing_ops: 8
  slug: kaseya-tickethistory-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNoteAttachments API from Kaseya — 5 operation(s) for ticketnoteattachments.
  name: Kaseya Ticket Note Attachments API
  phrasing_intents:
  - id: TicketNoteAttachments_QueryEntityInformation
    intent: Get entity information for ticket note attachments
    question: What does the ticket note attachment entity support, such as its general metadata?
  - id: TicketNoteAttachments_QueryFieldDefinitions
    intent: List field definitions for ticket note attachments
    question: Which fields make up a ticket note attachment record?
  - id: TicketNoteAttachments_UrlParameterQuery
    intent: Search ticket note attachments by text
    question: How do I find note attachments that mention a keyword?
  - id: TicketNoteAttachments_Query
    intent: Query ticket note attachments with a body filter
    question: Can I filter ticket note attachments with a JSON body filter?
  - id: TicketNoteAttachments_QueryItem
    intent: Get a ticket note attachment
    question: How do I fetch one note attachment by its ID?
  - id: TicketNoteAttachments_UrlParameterQueryCount
    intent: Count ticket note attachments by text
    question: How many note attachments mention a keyword?
  - id: TicketNoteAttachments_QueryCount
    intent: Count ticket note attachments with a body filter
    question: Can I count note attachments with a JSON body filter?
  phrasing_ops: 7
  slug: kaseya-ticketnoteattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNoteAttachmentsChild API from Kaseya — 2 operation(s) for ticketnoteattachmentschild.
  name: Kaseya Ticket Note Attachments Child API
  phrasing_intents:
  - id: TicketNoteAttachmentsChild_Query
    intent: List attachments on a ticket note
    question: What files are attached to a ticket note?
  - id: TicketNoteAttachmentsChild_CreateEntity
    intent: Attach a file to a ticket note
    question: How do I attach a file to a ticket note?
  - id: TicketNoteAttachmentsChild_QueryItem
    intent: Get a single file attached to a ticket note
    question: How do I fetch one attachment on a ticket note by its id?
  - id: TicketNoteAttachmentsChild_DeleteEntity
    intent: Delete an attachment from a ticket note
    question: How do I remove an attachment from a ticket note?
  phrasing_ops: 4
  slug: kaseya-ticketnoteattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNotes API from Kaseya — 6 operation(s) for ticketnotes.
  name: Kaseya Ticket Notes API
  phrasing_intents:
  - id: TicketNotes_UrlParameterQuery
    intent: Search ticket notes by text
    question: How do I find ticket notes that mention a specific word?
  - id: TicketNotes_Query
    intent: Search ticket notes with a POST body
    question: Can I send a complex ticket notes search in a POST body?
  - id: TicketNotes_QueryItem
    intent: Get one ticket note
    question: How do I read a single ticket note by ID?
  - id: TicketNotes_UrlParameterQueryCount
    intent: Count ticket notes matching text
    question: How many ticket notes mention a given word?
  - id: TicketNotes_QueryCount
    intent: Count ticket notes with a POST body
    question: Can I count ticket notes using a POST body filter?
  - id: TicketNotes_QueryEntityInformation
    intent: Get ticket note entity metadata
    question: Which object and field names does the ticket notes API use?
  - id: TicketNotes_QueryFieldDefinitions
    intent: Get ticket note field definitions
    question: What fields make up a ticket note?
  - id: TicketNotes_QueryUserDefinedFieldDefinitions
    intent: Get user defined fields for ticket notes
    question: Which user defined fields exist on ticket notes?
  phrasing_ops: 8
  slug: kaseya-ticketnotes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNotesChild API from Kaseya — 5 operation(s) for ticketnoteschild.
  name: Kaseya Ticket Notes Child API
  phrasing_intents:
  - id: TicketNotesChild_Query
    intent: List notes on a ticket
    question: What notes have been added to a ticket?
  - id: TicketNotesChild_UpdateEntity
    intent: Replace a ticket note
    question: How do I overwrite an existing ticket note?
  - id: TicketNotesChild_CreateEntity
    intent: Add a note to a ticket
    question: How do I add a note to a ticket?
  - id: TicketNotesChild_PatchEntity
    intent: Edit a ticket note
    question: Can I change just the title of a ticket note?
  - id: TicketNotesChild_QueryItem
    intent: Get one ticket note
    question: What does a specific ticket note say?
  - id: TicketNotesChild_QueryEntityInformation
    intent: Get ticket note field definitions
    question: Which fields can I set on a ticket note?
  - id: TicketNotesChild_QueryFieldDefinitions
    intent: List ticket note fields
    question: What are the standard fields on a ticket note?
  - id: TicketNotesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined ticket note fields
    question: Which user-defined fields exist on ticket notes?
  phrasing_ops: 8
  slug: kaseya-ticketnoteschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNoteWebhookExcludedResources API from Kaseya — 6 operation(s) for ticketnotewebhookexcludedresources.
  name: Kaseya Ticket Note Webhook Excluded Resources API
  phrasing_intents:
  - id: TicketNoteWebhookExcludedResources_UrlParameterQuery
    intent: Search excluded resources for ticket note webhooks
    question: Which ticket note webhook resources are excluded from sync?
  - id: TicketNoteWebhookExcludedResources_Query
    intent: Query excluded ticket note webhook resources
    question: How do I query the ticket note webhook excluded resources with a filter?
  - id: TicketNoteWebhookExcludedResources_QueryItem
    intent: Get one excluded ticket note webhook resource
    question: What is the definition of a single ticket note webhook excluded resource?
  - id: TicketNoteWebhookExcludedResources_UrlParameterQueryCount
    intent: Count excluded ticket note webhook resources
    question: How many ticket note webhook resources are excluded?
  - id: TicketNoteWebhookExcludedResources_QueryCount
    intent: Count excluded ticket note webhook resources with a filter
    question: How many ticket note webhook resources are excluded by my filter?
  - id: TicketNoteWebhookExcludedResources_QueryEntityInformation
    intent: Get ticket note webhook excluded resources entity info
    question: Which entities are excluded from the ticket note webhook?
  - id: TicketNoteWebhookExcludedResources_QueryFieldDefinitions
    intent: Get field definitions for excluded resources
    question: What field definitions apply to ticket note webhook excluded resources?
  - id: TicketNoteWebhookExcludedResources_QueryUserDefinedFieldDefinitions
    intent: Get user-defined fields for excluded resources
    question: Can I see the user-defined fields used for ticket note webhook exclusions?
  phrasing_ops: 8
  slug: kaseya-ticketnotewebhookexcludedresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNoteWebhookExcludedResourcesChild API from Kaseya — 5 operation(s) for ticketnotewebhookexcludedresourceschild.
  name: Kaseya Ticket Note Webhook Excluded Resources Child API
  phrasing_intents:
  - id: TicketNoteWebhookExcludedResourcesChild_Query
    intent: List resources excluded from a ticket note webhook
    question: Which resources are excluded from a ticket note webhook?
  - id: TicketNoteWebhookExcludedResourcesChild_CreateEntity
    intent: Exclude a resource from a ticket note webhook
    question: How do I stop a ticket note webhook from syncing a particular resource?
  - id: TicketNoteWebhookExcludedResourcesChild_QueryItem
    intent: Get one excluded resource on a ticket note webhook
    question: What resource is excluded at a given ID on a ticket note webhook?
  - id: TicketNoteWebhookExcludedResourcesChild_DeleteEntity
    intent: Remove an excluded resource from a ticket note webhook
    question: How do I stop excluding a resource from a ticket note webhook?
  - id: TicketNoteWebhookExcludedResourcesChild_QueryEntityInformation
    intent: Get the excluded resources entity definition
    question: What fields does the excluded resources entity have?
  - id: TicketNoteWebhookExcludedResourcesChild_QueryFieldDefinitions
    intent: List fields of excluded resources
    question: Which fields can I set on the excluded resources entity?
  - id: TicketNoteWebhookExcludedResourcesChild_QueryUserDefinedFieldDefinitions
    intent: Get UDF definitions for a note webhook
    question: What user defined fields are excluded from a ticket note webhook?
  phrasing_ops: 7
  slug: kaseya-ticketnotewebhookexcludedresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNoteWebhookFields API from Kaseya — 6 operation(s) for ticketnotewebhookfields.
  name: Kaseya Ticket Note Webhook Fields API
  phrasing_intents:
  - id: TicketNoteWebhookFields_UrlParameterQuery
    intent: Search ticket note webhook fields by text
    question: Which fields can be sent in a ticket note webhook?
  - id: TicketNoteWebhookFields_Query
    intent: Query ticket note webhook fields
    question: What fields are available on ticket note webhooks?
  - id: TicketNoteWebhookFields_QueryItem
    intent: Get one ticket note webhook field
    question: What are the details of a single ticket note webhook field?
  - id: TicketNoteWebhookFields_UrlParameterQueryCount
    intent: Count ticket note webhook fields by text
    question: How many ticket note webhook fields match a search?
  - id: TicketNoteWebhookFields_QueryCount
    intent: Count ticket note webhook fields
    question: How many ticket note webhook fields are there for a given filter?
  - id: TicketNoteWebhookFields_QueryEntityInformation
    intent: Get the ticket note webhook entity info
    question: What entity do ticket note webhooks belong to?
  - id: TicketNoteWebhookFields_QueryFieldDefinitions
    intent: List ticket note webhook field definitions
    question: What field definitions exist on ticket note webhooks?
  - id: TicketNoteWebhookFields_QueryUserDefinedFieldDefinitions
    intent: List user-defined ticket note fields
    question: Which user-defined fields are on ticket note webhooks?
  phrasing_ops: 8
  slug: kaseya-ticketnotewebhookfields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNoteWebhookFieldsChild API from Kaseya — 5 operation(s) for ticketnotewebhookfieldschild.
  name: Kaseya Ticket Note Webhook Fields Child API
  phrasing_intents:
  - id: TicketNoteWebhookFieldsChild_Query
    intent: List fields of a ticket note webhook
    question: Which fields can be included in a ticket note webhook?
  - id: TicketNoteWebhookFieldsChild_UpdateEntity
    intent: Update a ticket note webhook field
    question: How do I change a field shown on a ticket note webhook?
  - id: TicketNoteWebhookFieldsChild_CreateEntity
    intent: Add a field to a ticket note webhook
    question: How do I add a new field to a ticket note webhook?
  - id: TicketNoteWebhookFieldsChild_PatchEntity
    intent: Patch a ticket note field (V1.0)
    question: Can I partially update a ticket note field definition with the V1.0 API?
  - id: TicketNoteWebhookFieldsChild_QueryItem
    intent: Get one field of a ticket note webhook
    question: What settings does one field on a ticket note webhook have?
  - id: TicketNoteWebhookFieldsChild_DeleteEntity
    intent: Delete a ticket note field
    question: How do I remove a field from a ticket note webhook?
  - id: TicketNoteWebhookFieldsChild_QueryEntityInformation
    intent: Get ticket note webhook field metadata
    question: What metadata does the ticket note webhook fields entity have?
  - id: TicketNoteWebhookFieldsChild_QueryFieldDefinitions
    intent: Get ticket note webhook field definitions
    question: Which fields can be returned on a ticket note webhook?
  phrasing_ops: 9
  slug: kaseya-ticketnotewebhookfieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketNoteWebhooks API from Kaseya — 7 operation(s) for ticketnotewebhooks.
  name: Kaseya Ticket Note Webhooks API
  phrasing_intents:
  - id: TicketNoteWebhooks_UrlParameterQuery
    intent: Search ticket note webhooks by URL parameter
    question: How do I find ticket note webhooks by a search term in the URL?
  - id: TicketNoteWebhooks_Query
    intent: Query ticket note webhooks with a filter
    question: How do I filter ticket note webhooks with a POST body filter?
  - id: TicketNoteWebhooks_QueryItem
    intent: Get a ticket note webhook
    question: How do I look up one ticket note webhook by ID?
  - id: TicketNoteWebhooks_DeleteEntity
    intent: Delete a ticket note webhook
    question: How do I delete a ticket note webhook?
  - id: TicketNoteWebhooks_UrlParameterQueryCount
    intent: Count ticket note webhooks by URL parameter
    question: How many ticket note webhooks match a search term in the URL?
  - id: TicketNoteWebhooks_QueryCount
    intent: Count ticket note webhook subscriptions
    question: How many ticket note webhook subscriptions are configured?
  - id: TicketNoteWebhooks_UpdateEntity
    intent: Replace a ticket note webhook
    question: How do I replace a ticket note webhook's URL and name?
  - id: TicketNoteWebhooks_CreateEntity
    intent: Create a ticket note webhook
    question: How do I create a webhook that notifies me when ticket notes change?
  phrasing_ops: 12
  slug: kaseya-ticketnotewebhooks-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketRmaCredits API from Kaseya — 6 operation(s) for ticketrmacredits.
  name: Kaseya Ticket Rma Credits API
  phrasing_intents:
  - id: TicketRmaCredits_UrlParameterQuery
    intent: Search RMA credits by URL parameters
    question: How do I search RMA credits with a simple URL search?
  - id: TicketRmaCredits_Query
    intent: Search RMA credits with a POST body
    question: Can I filter RMA credits with a POST body search?
  - id: TicketRmaCredits_QueryItem
    intent: Get one RMA credit
    question: How do I look up a single RMA credit by ID?
  - id: TicketRmaCredits_UrlParameterQueryCount
    intent: Count RMA credits by URL parameters
    question: How many RMA credits match a text search?
  - id: TicketRmaCredits_QueryCount
    intent: Count RMA credits with a POST body
    question: Can I count RMA credits using a POST body filter?
  - id: TicketRmaCredits_QueryEntityInformation
    intent: List the RMA credit entity definition
    question: What fields make up the RMA credit record type?
  - id: TicketRmaCredits_QueryFieldDefinitions
    intent: List RMA credit field definitions
    question: What field definitions exist for RMA credits?
  - id: TicketRmaCredits_QueryUserDefinedFieldDefinitions
    intent: List RMA credit user-defined fields
    question: What custom fields exist on RMA credit records?
  phrasing_ops: 8
  slug: kaseya-ticketrmacredits-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketRmaCreditsChild API from Kaseya — 5 operation(s) for ticketrmacreditschild.
  name: Kaseya Ticket Rma Credits Child API
  phrasing_intents:
  - id: TicketRmaCreditsChild_Query
    intent: List RMA credits on a ticket
    question: What RMA credits have been issued against a repair ticket?
  - id: TicketRmaCreditsChild_UpdateEntity
    intent: Replace an RMA credit on a ticket
    question: How do I overwrite an existing RMA credit on a ticket?
  - id: TicketRmaCreditsChild_CreateEntity
    intent: Add an RMA credit to a ticket
    question: How do I add a new RMA credit to a repair ticket?
  - id: TicketRmaCreditsChild_PatchEntity
    intent: Change an RMA credit on a ticket
    question: Can I adjust just the amount of an RMA credit on a ticket?
  - id: TicketRmaCreditsChild_QueryItem
    intent: Get one RMA credit on a ticket
    question: What amount is a specific RMA credit on a ticket?
  - id: TicketRmaCreditsChild_DeleteEntity
    intent: Delete an RMA credit from a ticket
    question: How do I remove an RMA credit from a repair ticket?
  - id: TicketRmaCreditsChild_QueryEntityInformation
    intent: Get RMA credit field definitions
    question: Which fields can I set on an RMA credit?
  - id: TicketRmaCreditsChild_QueryFieldDefinitions
    intent: List RMA credit fields
    question: What fields make up an RMA credit record?
  phrasing_ops: 9
  slug: kaseya-ticketrmacreditschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Tickets API from Kaseya — 60 operation(s) for tickets.
  name: Kaseya Tickets API
  phrasing_intents:
  - id: Tickets_UrlParameterQuery
    intent: Search tickets with a URL query
    question: How do I search tickets using a URL query parameter?
  - id: Tickets_Query
    intent: Search tickets with a POST body
    question: Can I search tickets with a POST body filter?
  - id: Tickets_QueryItem
    intent: Get a ticket
    question: How do I look up one ticket by its ID?
  - id: Tickets_UrlParameterQueryCount
    intent: Count tickets with a URL query
    question: How many tickets match a URL search?
  - id: Tickets_QueryCount
    intent: Count tickets matching a filter
    question: How many tickets match a query filter in Autotask?
  - id: Tickets_UpdateEntity
    intent: Update a ticket
    question: How do I change a ticket's status or priority?
  - id: Tickets_CreateEntity
    intent: Create a ticket
    question: How do I open a new ticket for a customer?
  - id: Tickets_PatchEntity
    intent: Patch a ticket
    question: Can I partially update a ticket without resending all fields?
  phrasing_ops: 91
  slug: kaseya-tickets-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketSecondaryResources API from Kaseya — 6 operation(s) for ticketsecondaryresources.
  name: Kaseya Ticket Secondary Resources API
  phrasing_intents:
  - id: TicketSecondaryResources_UrlParameterQuery
    intent: Search ticket secondary resources by URL parameters
    question: How do I search ticket secondary resources with a simple URL search?
  - id: TicketSecondaryResources_Query
    intent: Search ticket secondary resources with a POST body
    question: Can I filter ticket secondary resources with a POST body search?
  - id: TicketSecondaryResources_QueryItem
    intent: Get one ticket secondary resource
    question: How do I look up a single ticket secondary resource by ID?
  - id: TicketSecondaryResources_UrlParameterQueryCount
    intent: Count ticket secondary resources by URL parameters
    question: How many ticket secondary resources match a given search?
  - id: TicketSecondaryResources_QueryCount
    intent: Count ticket secondary resources by filter
    question: How many ticket secondary resources match a filter body I POST?
  - id: TicketSecondaryResources_QueryEntityInformation
    intent: Get ticket secondary resource entity information
    question: What entity information does the ticket secondary resources endpoint expose?
  - id: TicketSecondaryResources_QueryFieldDefinitions
    intent: List ticket secondary resource field definitions
    question: What fields exist on a ticket secondary resource record?
  - id: TicketSecondaryResources_QueryUserDefinedFieldDefinitions
    intent: List ticket secondary resource user-defined fields
    question: Which user-defined fields have been set up for ticket secondary resources?
  phrasing_ops: 8
  slug: kaseya-ticketsecondaryresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketSecondaryResourcesChild API from Kaseya — 5 operation(s) for ticketsecondaryresourceschild.
  name: Kaseya Ticket Secondary Resources Child API
  phrasing_intents:
  - id: TicketSecondaryResourcesChild_Query
    intent: List secondary resources on a ticket
    question: What secondary resources are attached to a ticket?
  - id: TicketSecondaryResourcesChild_CreateEntity
    intent: Attach a secondary resource to a ticket
    question: How do I attach a secondary resource to a ticket?
  - id: TicketSecondaryResourcesChild_QueryItem
    intent: Get one secondary resource on a ticket
    question: How do I read a single secondary resource on a ticket?
  - id: TicketSecondaryResourcesChild_DeleteEntity
    intent: Remove a secondary resource from a ticket
    question: How do I remove a secondary resource from a ticket?
  - id: TicketSecondaryResourcesChild_QueryEntityInformation
    intent: Get secondary resource entity info for a ticket
    question: What entity type do secondary resources on a ticket use?
  - id: TicketSecondaryResourcesChild_QueryFieldDefinitions
    intent: List secondary resource fields for a ticket
    question: Which fields can a secondary resource on a ticket have?
  - id: TicketSecondaryResourcesChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for ticket secondary resources
    question: What user-defined fields exist for secondary resources on a ticket?
  phrasing_ops: 7
  slug: kaseya-ticketsecondaryresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketTagAssociations API from Kaseya — 6 operation(s) for tickettagassociations.
  name: Kaseya Ticket Tag Associations API
  phrasing_intents:
  - id: TicketTagAssociations_UrlParameterQuery
    intent: Search ticket tag associations by text
    question: How do I find ticket tag associations that match a search term?
  - id: TicketTagAssociations_Query
    intent: Search ticket tag associations with a filter
    question: Can I filter ticket tag associations by a condition?
  - id: TicketTagAssociations_QueryItem
    intent: Get a ticket tag association
    question: How do I look up one ticket tag association by ID?
  - id: TicketTagAssociations_UrlParameterQueryCount
    intent: Count ticket tag associations by text
    question: How many ticket tag associations match a search term?
  - id: TicketTagAssociations_QueryCount
    intent: Count ticket tag associations matching a filter
    question: Can I count ticket tag associations that match a filter?
  - id: TicketTagAssociations_QueryEntityInformation
    intent: List ticket tag association entity information
    question: What entity information is available for ticket tag associations?
  - id: TicketTagAssociations_QueryFieldDefinitions
    intent: List fields used for ticket tag associations
    question: Which standard fields are part of ticket tag associations?
  - id: TicketTagAssociations_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for ticket tag associations
    question: What custom fields are defined for ticket tag associations?
  phrasing_ops: 8
  slug: kaseya-tickettagassociations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketTagAssociationsChild API from Kaseya — 5 operation(s) for tickettagassociationschild.
  name: Kaseya Ticket Tag Associations Child API
  phrasing_intents:
  - id: TicketTagAssociationsChild_Query
    intent: List tags on a ticket
    question: Which tags are attached to a ticket?
  - id: TicketTagAssociationsChild_CreateEntity
    intent: Attach a tag to a ticket
    question: How do I tag a ticket with a tag?
  - id: TicketTagAssociationsChild_QueryItem
    intent: Get one tag association on a ticket
    question: What tag is attached to a ticket at a given association ID?
  - id: TicketTagAssociationsChild_DeleteEntity
    intent: Remove a tag from a ticket
    question: How do I untag a ticket?
  - id: TicketTagAssociationsChild_QueryEntityInformation
    intent: Get tag association metadata
    question: What does the ticket tag association entity look like?
  - id: TicketTagAssociationsChild_QueryFieldDefinitions
    intent: List fields on ticket tag associations
    question: Which fields make up a ticket tag association?
  - id: TicketTagAssociationsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on ticket tag associations
    question: Which user-defined fields are on ticket tag associations?
  phrasing_ops: 7
  slug: kaseya-tickettagassociationschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketWebhookExcludedResources API from Kaseya — 6 operation(s) for ticketwebhookexcludedresources.
  name: Kaseya Ticket Webhook Excluded Resources API
  phrasing_intents:
  - id: TicketWebhookExcludedResources_UrlParameterQuery
    intent: Search excluded resources by name
    question: Which resources are excluded from ticket webhooks in my Autotask account?
  - id: TicketWebhookExcludedResources_Query
    intent: Filter excluded resources with a POST body
    question: Can I filter excluded resources with a POST body and a filter expression?
  - id: TicketWebhookExcludedResources_QueryItem
    intent: Get one excluded resource
    question: How do I look up a single excluded resource by ID?
  - id: TicketWebhookExcludedResources_UrlParameterQueryCount
    intent: Count excluded resources by name
    question: How many resources are excluded from ticket webhooks?
  - id: TicketWebhookExcludedResources_QueryCount
    intent: Count entities excluded from ticket webhooks
    question: How many entities are excluded from ticket webhooks in my tenant?
  - id: TicketWebhookExcludedResources_QueryEntityInformation
    intent: Get excluded resource entity information
    question: What resource type and key does the excluded resource entity have?
  - id: TicketWebhookExcludedResources_QueryFieldDefinitions
    intent: List the field definitions of excluded resources
    question: Which fields make up the entity excluded from ticket webhooks?
  - id: TicketWebhookExcludedResources_QueryUserDefinedFieldDefinitions
    intent: List user defined field definitions
    question: What user defined fields can be exposed on excluded resources?
  phrasing_ops: 8
  slug: kaseya-ticketwebhookexcludedresources-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketWebhookExcludedResourcesChild API from Kaseya — 5 operation(s) for ticketwebhookexcludedresourceschild.
  name: Kaseya Ticket Webhook Excluded Resources Child API
  phrasing_intents:
  - id: TicketWebhookExcludedResourcesChild_Query
    intent: List resources excluded from a ticket webhook
    question: Which resources are excluded from a ticket webhook?
  - id: TicketWebhookExcludedResourcesChild_CreateEntity
    intent: Exclude a resource from a ticket webhook
    question: How do I stop a ticket webhook from sending a particular resource?
  - id: TicketWebhookExcludedResourcesChild_QueryItem
    intent: Get one excluded resource on a ticket webhook
    question: What are the details of a single excluded resource on a ticket webhook?
  - id: TicketWebhookExcludedResourcesChild_DeleteEntity
    intent: Remove an excluded resource from a ticket webhook
    question: How do I stop excluding a resource from a ticket webhook?
  - id: TicketWebhookExcludedResourcesChild_QueryEntityInformation
    intent: Get excluded resource metadata for a ticket webhook
    question: What metadata does the excluded resource entity have for a ticket webhook?
  - id: TicketWebhookExcludedResourcesChild_QueryFieldDefinitions
    intent: List fields of excluded resources on a ticket webhook
    question: Which fields can I set on the excluded resource entity of a ticket webhook?
  - id: TicketWebhookExcludedResourcesChild_QueryUserDefinedFieldDefinitions
    intent: Get user field definitions excluded from ticket webhooks
    question: Which user defined fields are excluded from ticket webhooks?
  phrasing_ops: 7
  slug: kaseya-ticketwebhookexcludedresourceschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketWebhookFields API from Kaseya — 6 operation(s) for ticketwebhookfields.
  name: Kaseya Ticket Webhook Fields API
  phrasing_intents:
  - id: TicketWebhookFields_UrlParameterQuery
    intent: Search ticket webhook fields by name
    question: Which fields can be sent in a ticket webhook?
  - id: TicketWebhookFields_Query
    intent: Query ticket webhook fields with a filter
    question: How do I get the fields available in ticket webhooks?
  - id: TicketWebhookFields_QueryItem
    intent: Get one ticket webhook field definition
    question: What does a single ticket webhook field definition look like?
  - id: TicketWebhookFields_UrlParameterQueryCount
    intent: Count ticket webhook fields by name
    question: How many fields are in ticket webhooks?
  - id: TicketWebhookFields_QueryCount
    intent: Count ticket webhook field records by filter
    question: How do I get a record count of ticket webhook fields using a filter expression?
  - id: TicketWebhookFields_QueryEntityInformation
    intent: Get the ticket webhook entity definition
    question: What entity is the ticket webhook built on?
  - id: TicketWebhookFields_QueryFieldDefinitions
    intent: List ticket webhook field definitions
    question: What field names and data types are defined for the ticket webhook?
  - id: TicketWebhookFields_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions on ticket webhooks
    question: What custom fields are defined for the ticket webhook?
  phrasing_ops: 8
  slug: kaseya-ticketwebhookfields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketWebhookFieldsChild API from Kaseya — 5 operation(s) for ticketwebhookfieldschild.
  name: Kaseya Ticket Webhook Fields Child API
  phrasing_intents:
  - id: TicketWebhookFieldsChild_Query
    intent: List fields of a ticket webhook
    question: Which fields can be included in a ticket webhook?
  - id: TicketWebhookFieldsChild_UpdateEntity
    intent: Update fields on a ticket webhook
    question: How do I change which fields a ticket webhook sends?
  - id: TicketWebhookFieldsChild_CreateEntity
    intent: Add fields to a ticket webhook
    question: How do I add new fields to an existing ticket webhook?
  - id: TicketWebhookFieldsChild_PatchEntity
    intent: Patch fields on a ticket webhook
    question: How do I mark a ticket webhook field as always visible?
  - id: TicketWebhookFieldsChild_QueryItem
    intent: Get one field of a ticket webhook
    question: How do I read a single field on a ticket webhook?
  - id: TicketWebhookFieldsChild_DeleteEntity
    intent: Delete a field from a ticket webhook
    question: How do I remove a field from a ticket webhook?
  - id: TicketWebhookFieldsChild_QueryEntityInformation
    intent: Get a ticket webhook's field entity info
    question: What entity information does a ticket webhook's field collection have?
  - id: TicketWebhookFieldsChild_QueryFieldDefinitions
    intent: List all field definitions for a webhook
    question: Which field definitions can be used in a ticket webhook?
  phrasing_ops: 9
  slug: kaseya-ticketwebhookfieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketWebhooks API from Kaseya — 7 operation(s) for ticketwebhooks.
  name: Kaseya Ticket Webhooks API
  phrasing_intents:
  - id: TicketWebhooks_UrlParameterQuery
    intent: Search ticket webhooks by URL parameter
    question: Can I search ticket webhooks by a URL parameter?
  - id: TicketWebhooks_Query
    intent: Query ticket webhooks with a filter
    question: Can I filter ticket webhooks with a query?
  - id: TicketWebhooks_QueryItem
    intent: Get a ticket webhook
    question: Can I look up one ticket webhook by ID?
  - id: TicketWebhooks_DeleteEntity
    intent: Delete a ticket webhook
    question: Can I delete a ticket webhook?
  - id: TicketWebhooks_UrlParameterQueryCount
    intent: Count ticket webhooks by URL parameter
    question: How many ticket webhooks match a URL parameter search?
  - id: TicketWebhooks_QueryCount
    intent: Count tickets that match a webhook filter
    question: How many tickets match a webhook filter?
  - id: TicketWebhooks_UpdateEntity
    intent: Update a ticket webhook
    question: Can I change the URL or status of an existing ticket webhook?
  - id: TicketWebhooks_CreateEntity
    intent: Create a ticket webhook
    question: Can I subscribe a URL to receive ticket events?
  phrasing_ops: 12
  slug: kaseya-ticketwebhooks-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketWebhookUdfFields API from Kaseya — 6 operation(s) for ticketwebhookudffields.
  name: Kaseya Ticket Webhook Udf Fields API
  phrasing_intents:
  - id: TicketWebhookUdfFields_UrlParameterQuery
    intent: Search ticket webhook UDF fields by name
    question: How do I find the user-defined fields used in ticket webhooks by searching their name?
  - id: TicketWebhookUdfFields_Query
    intent: Query ticket webhook UDF fields with a body filter
    question: Can I filter ticket webhook UDF fields with a POST body filter?
  - id: TicketWebhookUdfFields_QueryItem
    intent: Get one ticket webhook UDF field
    question: How do I fetch a single ticket webhook user-defined field by id?
  - id: TicketWebhookUdfFields_UrlParameterQueryCount
    intent: Count ticket webhook UDF fields by name
    question: How many ticket webhook UDF fields match a search term?
  - id: TicketWebhookUdfFields_QueryCount
    intent: Count ticket webhook UDF fields by body filter
    question: How many ticket webhook UDF field records satisfy a JSON filter I send in the request body?
  - id: TicketWebhookUdfFields_QueryEntityInformation
    intent: Get ticket webhook UDF entity information
    question: What entity information is exposed for ticket webhook UDF fields?
  - id: TicketWebhookUdfFields_QueryFieldDefinitions
    intent: List standard field definitions of ticket webhook UDF entity
    question: Which standard fields does the ticket webhook UDF field entity define?
  - id: TicketWebhookUdfFields_QueryUserDefinedFieldDefinitions
    intent: List custom field definitions on ticket webhook UDF entity
    question: Which custom user-defined fields are configured on the ticket webhook UDF field entity?
  phrasing_ops: 8
  slug: kaseya-ticketwebhookudffields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TicketWebhookUdfFieldsChild API from Kaseya — 5 operation(s) for ticketwebhookudffieldschild.
  name: Kaseya Ticket Webhook Udf Fields Child API
  phrasing_intents:
  - id: TicketWebhookUdfFieldsChild_Query
    intent: List UDF fields on a ticket webhook
    question: Which user-defined fields are configured on a ticket webhook?
  - id: TicketWebhookUdfFieldsChild_UpdateEntity
    intent: Update custom field settings for a ticket webhook
    question: How do I make a custom field visible in every ticket webhook notification?
  - id: TicketWebhookUdfFieldsChild_CreateEntity
    intent: Add a UDF field to a ticket webhook
    question: How do I subscribe a new user-defined field to a ticket webhook?
  - id: TicketWebhookUdfFieldsChild_PatchEntity
    intent: Change a ticket webhook's UDF field settings
    question: Can I change just the display flag on a field in a ticket webhook?
  - id: TicketWebhookUdfFieldsChild_QueryItem
    intent: Get one UDF field on a ticket webhook
    question: What are the settings of a specific user-defined field on a ticket webhook?
  - id: TicketWebhookUdfFieldsChild_DeleteEntity
    intent: Remove a UDF field from a ticket webhook
    question: How do I stop a ticket webhook from sending a user-defined field?
  - id: TicketWebhookUdfFieldsChild_QueryEntityInformation
    intent: Get UDF field metadata for a ticket webhook
    question: What metadata does the UDF field collection on a ticket webhook have?
  - id: TicketWebhookUdfFieldsChild_QueryFieldDefinitions
    intent: List all UDF field definitions for a webhook
    question: Which user-defined fields can I subscribe to on a ticket webhook?
  phrasing_ops: 9
  slug: kaseya-ticketwebhookudffieldschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TimeEntryAttachments API from Kaseya — 5 operation(s) for timeentryattachments.
  name: Kaseya Time Entry Attachments API
  phrasing_intents:
  - id: TimeEntryAttachments_QueryEntityInformation
    intent: Get time entry attachment entity info
    question: What fields and types does the time entry attachments entity use?
  - id: TimeEntryAttachments_QueryFieldDefinitions
    intent: List time entry attachment fields
    question: Which fields are available on time entry attachments?
  - id: TimeEntryAttachments_UrlParameterQuery
    intent: Search time entry attachments by URL
    question: How do I search time entry attachments using a URL parameter?
  - id: TimeEntryAttachments_Query
    intent: Query time entry attachments
    question: Can I query time entry attachments with a filter?
  - id: TimeEntryAttachments_QueryItem
    intent: Get a time entry attachment
    question: How do I fetch one time entry attachment by ID?
  - id: TimeEntryAttachments_UrlParameterQueryCount
    intent: Count time entry attachments by URL
    question: How many time entry attachments match a URL search?
  - id: TimeEntryAttachments_QueryCount
    intent: Count time entry attachments with a filter
    question: How many time entry attachments match a filter I define?
  phrasing_ops: 7
  slug: kaseya-timeentryattachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TimeEntryAttachmentsChild API from Kaseya — 2 operation(s) for timeentryattachmentschild.
  name: Kaseya Time Entry Attachments Child API
  phrasing_intents:
  - id: TimeEntryAttachmentsChild_Query
    intent: List attachments on a time entry
    question: What files are attached to a time entry?
  - id: TimeEntryAttachmentsChild_CreateEntity
    intent: Attach a file to a time entry
    question: How do I attach a file to a time entry?
  - id: TimeEntryAttachmentsChild_QueryItem
    intent: Get one attachment on a time entry
    question: How do I fetch a single attachment on a time entry?
  - id: TimeEntryAttachmentsChild_DeleteEntity
    intent: Delete an attachment from a time entry
    question: How do I remove a file from a time entry?
  phrasing_ops: 4
  slug: kaseya-timeentryattachmentschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TimeOffRequestsApprove API from Kaseya — 3 operation(s) for timeoffrequestsapprove.
  name: Kaseya Time Off Requests Approve API
  phrasing_intents:
  - id: TimeOffRequestsApprove_QueryEntityInformation
    intent: Get the time off approvals entity
    question: What time off requests entity does the time off approvals endpoint need?
  - id: TimeOffRequestsApprove_QueryFieldDefinitions
    intent: List fields on the time off approvals entity
    question: Which fields does the time off approval entity have?
  - id: TimeOffRequestsApprove_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields of the time off approval entity
    question: Which user-defined fields exist on the time off approval entity?
  phrasing_ops: 3
  slug: kaseya-timeoffrequestsapprove-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TimeOffRequestsApproveChild API from Kaseya — 4 operation(s) for timeoffrequestsapprovechild.
  name: Kaseya Time Off Requests Approve Child API
  phrasing_intents:
  - id: TimeOffRequestsApproveChild_CreateEntity
    intent: Approve a time off request
    question: How do I approve a time off request for a subordinate?
  - id: TimeOffRequestsApproveChild_QueryEntityInformation
    intent: Get the time off approval form
    question: What fields does the time off approval form have?
  - id: TimeOffRequestsApproveChild_QueryFieldDefinitions
    intent: List fields on the time off approval form
    question: Which fields are required on the time off approval form?
  - id: TimeOffRequestsApproveChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on the approval form
    question: What user-defined fields are on the time off approval form?
  phrasing_ops: 4
  slug: kaseya-timeoffrequestsapprovechild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TimeOffRequestsChild API from Kaseya — 5 operation(s) for timeoffrequestschild.
  name: Kaseya Time Off Requests Child API
  phrasing_intents:
  - id: TimeOffRequestsChild_Query
    intent: List time off requests for a resource
    question: Which time off requests have been submitted for a given resource?
  - id: TimeOffRequestsChild_UpdateEntity
    intent: Replace a time off request
    question: How do I fully overwrite an existing leave request?
  - id: TimeOffRequestsChild_CreateEntity
    intent: Create a time off request
    question: How do I submit a new leave request for a resource?
  - id: TimeOffRequestsChild_PatchEntity
    intent: Change fields on a time off request
    question: Can I change just the hours on an existing leave request?
  - id: TimeOffRequestsChild_QueryItem
    intent: Get one time off request
    question: What are the details of a specific leave request?
  - id: TimeOffRequestsChild_QueryEntityInformation
    intent: Get time off request field definitions
    question: Which fields can a time off request have?
  - id: TimeOffRequestsChild_QueryFieldDefinitions
    intent: List time off request fields
    question: What fields does a time off request record?
  - id: TimeOffRequestsChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined time off request fields
    question: Which user-defined fields exist on time off requests?
  phrasing_ops: 8
  slug: kaseya-timeoffrequestschild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TimeOffRequestsReject API from Kaseya — 3 operation(s) for timeoffrequestsreject.
  name: Kaseya Time Off Requests Reject API
  phrasing_intents:
  - id: TimeOffRequestsReject_QueryEntityInformation
    intent: Get the time-off reject entity information
    question: What does the entity information for rejecting time off requests look like?
  - id: TimeOffRequestsReject_QueryFieldDefinitions
    intent: List standard fields for time-off reject entity
    question: Which standard fields make up the time off request reject entity?
  - id: TimeOffRequestsReject_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for time-off reject entity
    question: Which user-defined fields exist on the time off request reject entity?
  phrasing_ops: 3
  slug: kaseya-timeoffrequestsreject-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The TimeOffRequestsRejectChild API from Kaseya — 4 operation(s) for timeoffrequestsrejectchild.
  name: Kaseya Time Off Requests Reject Child API
  phrasing_intents:
  - id: TimeOffRequestsRejectChild_CreateEntity
    intent: Reject a time off request
    question: How do I reject a time off request through the API?
  - id: TimeOffRequestsRejectChild_QueryEntityInformation
    intent: Get the reject form for a time off request
    question: What fields does the time off rejection form have?
  - id: TimeOffRequestsRejectChild_QueryFieldDefinitions
    intent: List fields on the time off rejection form
    question: Which fields are required on a time off rejection?
  - id: TimeOffRequestsRejectChild_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on the time off rejection form
    question: What custom fields appear on the time off rejection form?
  phrasing_ops: 4
  slug: kaseya-timeoffrequestsrejectchild-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The UserDefinedFieldDefinitions API from Kaseya — 7 operation(s) for userdefinedfielddefinitions.
  name: Kaseya User Defined Field Definitions API
  phrasing_intents:
  - id: UserDefinedFieldDefinitions_UrlParameterQuery
    intent: Search user defined field definitions by name
    question: How do I find a user defined field definition by its name?
  - id: UserDefinedFieldDefinitions_Query
    intent: Query user defined field definitions with a filter
    question: Can I filter user defined field definitions by a condition?
  - id: UserDefinedFieldDefinitions_QueryItem
    intent: Get a user defined field definition
    question: How do I look up one user defined field definition by ID?
  - id: UserDefinedFieldDefinitions_UrlParameterQueryCount
    intent: Count user defined field definitions by name
    question: How many user defined field definitions match a name?
  - id: UserDefinedFieldDefinitions_QueryCount
    intent: Count UDF definitions with a POST filter query
    question: How many user defined field definitions match a filter body I post?
  - id: UserDefinedFieldDefinitions_UpdateEntity
    intent: Replace a user defined field definition
    question: How do I fully replace an existing user defined field definition?
  - id: UserDefinedFieldDefinitions_CreateEntity
    intent: Create a user defined field definition
    question: How do I add a new user defined field to a record type?
  - id: UserDefinedFieldDefinitions_PatchEntity
    intent: Update a user defined field definition
    question: Can I change just the name or format of an existing user defined field definition?
  phrasing_ops: 11
  slug: kaseya-userdefinedfielddefinitions-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The UserDefinedFieldListItems API from Kaseya — 6 operation(s) for userdefinedfieldlistitems.
  name: Kaseya User Defined Field List Items API
  phrasing_intents:
  - id: UserDefinedFieldListItems_UrlParameterQuery
    intent: Search user defined field list items by name
    question: How do I find a user defined field list item by its name?
  - id: UserDefinedFieldListItems_Query
    intent: Query user defined field list items with a filter
    question: How do I filter user defined field list items with a POST body?
  - id: UserDefinedFieldListItems_QueryItem
    intent: Get one user defined field list item
    question: How do I fetch a single user defined field list item by ID?
  - id: UserDefinedFieldListItems_UrlParameterQueryCount
    intent: Count user defined field list items by name
    question: How many user defined field list items match a name?
  - id: UserDefinedFieldListItems_QueryCount
    intent: Count list items matching a filter body
    question: How many user defined field list items match a filter I send in a POST body?
  - id: UserDefinedFieldListItems_QueryEntityInformation
    intent: Get entity information for list items
    question: What general entity information is available for user defined field list items?
  - id: UserDefinedFieldListItems_QueryFieldDefinitions
    intent: List field definitions for list items
    question: What standard fields can I query on user defined field list items?
  - id: UserDefinedFieldListItems_QueryUserDefinedFieldDefinitions
    intent: List user defined fields on list items
    question: Which custom user defined fields are set up on the list items entity?
  phrasing_ops: 8
  slug: kaseya-userdefinedfieldlistitems-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The UserDefinedFieldListItemsChild API from Kaseya — 5 operation(s) for userdefinedfieldlistitemschild.
  name: Kaseya User Defined Field List Items Child API
  phrasing_intents:
  - id: UserDefinedFieldListItemsChild_Query
    intent: List the items of a UDF list field
    question: What values can I pick from a user defined field that is a list?
  - id: UserDefinedFieldListItemsChild_UpdateEntity
    intent: Replace a UDF list item
    question: How do I overwrite a single item in a user defined field list?
  - id: UserDefinedFieldListItemsChild_CreateEntity
    intent: Add an item to a UDF list
    question: How do I add a new value to a user defined field list?
  - id: UserDefinedFieldListItemsChild_PatchEntity
    intent: Update a UDF list item
    question: How do I change just the display value of a UDF list item?
  - id: UserDefinedFieldListItemsChild_QueryItem
    intent: Get one UDF list item
    question: What value and export code does a specific UDF list item have?
  - id: UserDefinedFieldListItemsChild_QueryEntityInformation
    intent: Get UDF list field metadata
    question: What metadata is stored on a user defined field list field?
  - id: UserDefinedFieldListItemsChild_QueryFieldDefinitions
    intent: List the fields of a UDF list field
    question: Which fields does a user defined field list field have?
  - id: UserDefinedFieldListItemsChild_QueryUserDefinedFieldDefinitions
    intent: Query user-defined field definitions on a UDF's list items
    question: Which user-defined field definitions apply to the list items of a UDF?
  phrasing_ops: 8
  slug: kaseya-userdefinedfieldlistitemschild-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Users API from Kaseya — 1 operation(s) for users.
  name: Kaseya Users API
  phrasing_intents:
  - id: DownloadProfilePicture
    intent: Download a user's profile picture
    question: How do I download a user's profile photo?
  phrasing_ops: 1
  slug: kaseya-users-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on accounts
  name: Kaseya /v2/account API
  phrasing_intents:
  - id: createAccountVariable
    intent: Create an account variable
    question: How do I add a custom variable to my account?
  - id: updateAccountVariable
    intent: Update an account variable
    question: How do I change the value of an existing account variable?
  - id: deleteAccountVariable
    intent: Delete an account variable
    question: How do I remove an account variable?
  - id: getUserAccount
    intent: Get my account data
    question: What account data is stored for my user?
  - id: getAccountVariables
    intent: List account variables
    question: Which custom variables exist in my account?
  - id: getUsers
    intent: List users in my account
    question: Who are the users in my account?
  - id: getSites
    intent: List sites in my account
    question: Which sites are in my account?
  - id: getDnetSiteMappings
    intent: List sites with dnet network IDs
    question: Which of my sites have a dnet network ID mapped?
  phrasing_ops: 12
  slug: kaseya-v2-account-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Fetching RMM Activity Logs
  name: Kaseya /v2/activity Logs API
  phrasing_intents:
  - id: getActivities
    intent: List activity logs
    question: Who changed what on my sites last week?
  phrasing_ops: 1
  slug: kaseya-v2-activity-logs-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on alerts
  name: Kaseya /v2/alert API
  phrasing_intents:
  - id: unmuteAlert
    intent: Unmute an alert
    question: Can I unmute an alert that was muted?
  - id: resolveAlert
    intent: Resolve an alert
    question: How do I mark an alert as resolved?
  - id: muteAlert
    intent: Mute an alert
    question: Can I mute an alert so it stops firing?
  - id: getAlert
    intent: Get an alert
    question: What is the current state of an alert?
  phrasing_ops: 4
  slug: kaseya-v2-alert-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on audit data
  name: Kaseya /v2/audit API
  phrasing_intents:
  - id: getPrinterAudit
    intent: Get a printer's audit data
    question: What has changed on a printer device since the last audit?
  - id: getEsxiHostAudit
    intent: Get an ESXi host's audit data
    question: What has changed on an ESXi host since the last audit?
  - id: getDeviceAudit
    intent: Get audit data for a device
    question: What changes were made to a particular device over time?
  - id: getDeviceAuditSoftware
    intent: Get a device's audited software
    question: Which software is installed on a device according to the audit?
  - id: getDeviceAuditByMacAddress
    intent: Get a device's audit data by MAC address
    question: What has changed on the device with a given MAC address?
  phrasing_ops: 5
  slug: kaseya-v2-audit-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on devices
  name: Kaseya /v2/device API
  phrasing_intents:
  - id: moveDevice
    intent: Move a device to another site
    question: How do I move a device from one site to another?
  - id: createQuickJob
    intent: Create a quick job on a device
    question: Can I run a quick job on a device through the API?
  - id: setWarrantyData
    intent: Set a device's warranty date
    question: How do I record when a device's warranty expires?
  - id: setUdfFields_1
    intent: Set user-defined fields on a device
    question: How do I store custom data on a device?
  - id: getByUid_1
    intent: Get a device by its UID
    question: How do I look up a device by its UID?
  - id: getDevicePatches
    intent: List a device's patches
    question: Which patches are installed on a device?
  - id: getDeviceResolvedAlerts
    intent: List a device's resolved alerts
    question: What alerts have been resolved on a device?
  - id: getDeviceOpenAlerts
    intent: List a device's open alerts
    question: Which alerts are still open on a device?
  phrasing_ops: 10
  slug: kaseya-v2-device-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on filters
  name: Kaseya /v2/filter API
  phrasing_intents:
  - id: getDefaultsFilters
    intent: List the default device filters
    question: What default device filters are available to group my devices?
  - id: getCustomFilters
    intent: List my custom device filters
    question: Which custom device filters have I saved for grouping devices?
  phrasing_ops: 2
  slug: kaseya-v2-filter-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on jobs
  name: Kaseya /v2/job API
  phrasing_intents:
  - id: get_1
    intent: Get a job's details
    question: How do I see the details of a scheduled job?
  - id: getJobResults
    intent: Get a job's results on a device
    question: How do I see what a scheduled job returned on a specific device?
  - id: getStdOut
    intent: Get a job's stdout output
    question: Where do I read the standard output a job produced?
  - id: getStdErr
    intent: Get a job's stderr output
    question: Where do I read the standard error a job produced?
  - id: getJobComponents
    intent: List the components of a job
    question: What components make up a scheduled job?
  phrasing_ops: 5
  slug: kaseya-v2-job-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on sites
  name: Kaseya /v2/site API
  phrasing_intents:
  - id: create
    intent: Create a site
    question: How do I create a new site for a customer?
  - id: createSiteVariable
    intent: Create a site variable
    question: How do I add a custom variable to a site?
  - id: getSite
    intent: Get a site's details
    question: How many devices does a site have?
  - id: update
    intent: Rename or update a site
    question: How do I rename a site?
  - id: updateSiteVariable
    intent: Update a site variable
    question: How do I change the value of a site variable?
  - id: deleteSiteVariable
    intent: Delete a site variable
    question: How do I remove a custom variable from a site?
  - id: updateProxy
    intent: Set or change a site's proxy
    question: How do I configure a proxy for a site?
  - id: deleteProxy
    intent: Remove a site's proxy settings
    question: How do I clear the proxy settings from a site?
  phrasing_ops: 16
  slug: kaseya-v2-site-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: RMM API System operations
  name: Kaseya /v2/system API
  phrasing_intents:
  - id: getStatus
    intent: Get the system status
    question: When did the system start and what version is it on?
  - id: get
    intent: Check the request rate status
    question: What is my account's API request rate limit and how much is used?
  - id: getPaginationConfigurations
    intent: Get the pagination settings
    question: What pagination settings does the API use?
  phrasing_ops: 3
  slug: kaseya-v2-system-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on users
  name: Kaseya /v2/user API
  phrasing_intents:
  - id: resetApiKeys
    intent: Reset my API access and secret keys
    question: How do I rotate my API keys so the old ones stop working?
  phrasing_ops: 1
  slug: kaseya-v2-user-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on accounts (v3 API)
  name: Kaseya /v3/account API
  phrasing_intents:
  - id: getUserAccountDevices
    intent: List devices in my account
    question: Which devices are in my account?
  phrasing_ops: 1
  slug: kaseya-v3-account-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on devices (v3 API)
  name: Kaseya /v3/device API
  phrasing_intents:
  - id: setUdfFields
    intent: Set user defined fields on a device
    question: How do I set custom fields on a device by its UID?
  - id: getByUid
    intent: Get a device by its UID
    question: How do I look up a device's data by its UID?
  - id: getByMacAddress
    intent: Find a device by MAC address
    question: Which device has a particular MAC address?
  - id: getById
    intent: Get a device by its numeric device ID
    question: Can I fetch a single device using its numeric device ID?
  phrasing_ops: 4
  slug: kaseya-v3-device-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: Operations on sites (v3 API)
  name: Kaseya /v3/site API
  phrasing_intents:
  - id: getSiteDevices
    intent: List devices at a site
    question: Which devices are connected to a particular site?
  phrasing_ops: 1
  slug: kaseya-v3-site-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Views API from Kaseya — 8 operation(s) for views.
  name: Kaseya Views API
  phrasing_intents:
  - id: GetViews
    intent: List saved views in a module
    question: Which saved views exist in a particular module?
  - id: GetViewSearchValues
    intent: Get the search values of a view
    question: What search values are saved in a view?
  - id: DeleteView
    intent: Delete a saved view
    question: How do I delete a saved view?
  - id: GetViewDetailsValues
    intent: Get the column values of a view
    question: Which columns are shown in a saved view?
  - id: PostView
    intent: Create a saved view in a module
    question: How do I save a new view in a module?
  - id: PutView
    intent: Update a saved view's search and column layout
    question: How do I change the search values of an existing view?
  - id: PutViewInfo
    intent: Rename a saved view
    question: How do I rename a saved view?
  - id: GetViewShareSettings
    intent: Get a view's share settings
    question: Who can see a saved view?
  phrasing_ops: 9
  slug: kaseya-views-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The VSA API from Kaseya — 1 operation(s) for vsa.
  name: Kaseya VSA API
  phrasing_intents:
  - id: GetVsaAccessInfo
    intent: Get VSA access details for an integration
    question: What credentials does my integration need to connect to VSA?
  phrasing_ops: 1
  slug: kaseya-vsa-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The VSAAsset API from Kaseya — 1 operation(s) for vsaasset.
  name: Kaseya VSA Asset API
  phrasing_intents:
  - id: GetVsaHardwareAssetTickets
    intent: List tickets for a VSA hardware asset
    question: What tickets are open against a VSA hardware asset?
  phrasing_ops: 1
  slug: kaseya-vsaasset-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Warehouse API from Kaseya — 1 operation(s) for warehouse.
  name: Kaseya Warehouse API
  phrasing_intents:
  - id: GetWarehouseLookups
    intent: Look up warehouse codes
    question: What warehouse codes are available for inventory?
  phrasing_ops: 1
  slug: kaseya-warehouse-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The WebhookDeliveryLog API from Kaseya — 3 operation(s) for webhookdeliverylog.
  name: Kaseya Webhook Delivery Log API
  phrasing_intents:
  - id: GetWebhookDeliveryLogsList
    intent: Search a webhook's delivery logs
    question: Which of my webhooks failed to deliver?
  - id: GetWebhookDeliveryLog
    intent: Get one webhook delivery log
    question: What happened when a specific webhook delivery failed?
  - id: PostWebhookDeliveryLogsRedelivery
    intent: Redeliver a failed webhook delivery
    question: How do I resend a webhook that failed to deliver?
  phrasing_ops: 3
  slug: kaseya-webhookdeliverylog-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The WebhookEventErrorLogs API from Kaseya — 6 operation(s) for webhookeventerrorlogs.
  name: Kaseya Webhook Event Error Logs API
  phrasing_intents:
  - id: WebhookEventErrorLogs_UrlParameterQuery
    intent: Search webhook event error logs by URL search
    question: How do I find webhook event error logs matching a search term in the URL parameters?
  - id: WebhookEventErrorLogs_Query
    intent: Query webhook event error logs with a filter
    question: Can I filter webhook event error logs with a WHERE clause?
  - id: WebhookEventErrorLogs_QueryItem
    intent: Get a webhook event error log
    question: How do I look up one webhook event error log by ID?
  - id: WebhookEventErrorLogs_DeleteEntity
    intent: Delete a webhook event error log
    question: How do I remove a webhook event error log?
  - id: WebhookEventErrorLogs_UrlParameterQueryCount
    intent: Count webhook event error logs by URL search
    question: How many webhook event error logs match a search term?
  - id: WebhookEventErrorLogs_QueryCount
    intent: Count webhook error logs using a filter
    question: How many webhook event error logs satisfy a JSON filter I send in the request body?
  - id: WebhookEventErrorLogs_QueryEntityInformation
    intent: Get webhook error log entity information
    question: What does the entity information for webhook event error logs say about what the entity supports?
  - id: WebhookEventErrorLogs_QueryFieldDefinitions
    intent: List webhook error log field definitions
    question: What data type is each field of a webhook event error log?
  phrasing_ops: 9
  slug: kaseya-webhookeventerrorlogs-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Workflow API from Kaseya — 9 operation(s) for workflow.
  name: Kaseya Workflow API
  phrasing_intents:
  - id: GetWorkflow
    intent: Get a workflow
    question: How do I look up one workflow by its ID?
  - id: DeleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow?
  - id: PutWorkflow
    intent: Replace a workflow's full definition
    question: How do I overwrite a workflow with a complete new definition?
  - id: PatchWorkflow
    intent: Update a workflow
    question: How do I change the settings of an existing workflow?
  - id: PostWorkflow
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: CloneWorkflow
    intent: Clone a workflow
    question: How do I copy an existing workflow?
  - id: GetWorkflowsList
    intent: Search workflows
    question: How do I find workflows matching a filter?
  - id: GetWorkflowTimeZoneAndWorkingHours
    intent: Get a location's working hours
    question: What are the working hours for a location?
  phrasing_ops: 12
  slug: kaseya-workflow-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The WorkforcePlanner API from Kaseya — 4 operation(s) for workforceplanner.
  name: Kaseya Workforce Planner API
  phrasing_intents:
  - id: GetWorkforcePlanner
    intent: Search workforce planner task assignments
    question: How do I see who is assigned to a task in the workforce planner?
  - id: PutWorkforcePlannerPeriod
    intent: Assign hours to a task member
    question: How do I assign a team member to a task for a date range?
  - id: DismissWorkforcePlannerPeriodWarning
    intent: Dismiss a workforce planner warning
    question: How do I clear a warning on a task member hour?
  - id: SplitWorkforcePlannerPeriod
    intent: Split a task member hour period
    question: How do I break a task member hour into two separate periods?
  phrasing_ops: 4
  slug: kaseya-workforceplanner-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The WorkforcePlannerLogs API from Kaseya — 1 operation(s) for workforceplannerlogs.
  name: Kaseya Workforce Planner Logs API
  phrasing_intents:
  - id: GetWorkforcePlannerLogsList
    intent: Search workforce planner logs
    question: Can I filter workforce planner logs by a date range?
  phrasing_ops: 1
  slug: kaseya-workforceplannerlogs-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The WorkTypeModifiers API from Kaseya — 7 operation(s) for worktypemodifiers.
  name: Kaseya Work Type Modifiers API
  phrasing_intents:
  - id: WorkTypeModifiers_UrlParameterQuery
    intent: Search work type modifiers by name
    question: How do I find work type modifiers whose name matches a keyword?
  - id: WorkTypeModifiers_Query
    intent: Query work type modifiers with a filter
    question: Can I filter work type modifiers and page through the results?
  - id: WorkTypeModifiers_QueryItem
    intent: Get a work type modifier
    question: How do I look up one work type modifier by ID?
  - id: WorkTypeModifiers_UrlParameterQueryCount
    intent: Count work type modifiers matching a keyword
    question: How many work type modifiers match a keyword?
  - id: WorkTypeModifiers_QueryCount
    intent: Count work type modifiers via a count query
    question: What's the total number of work type modifiers in my Autotask account?
  - id: WorkTypeModifiers_UpdateEntity
    intent: Replace a work type modifier
    question: How do I overwrite a work type modifier's type and value?
  - id: WorkTypeModifiers_PatchEntity
    intent: Change a work type modifier's type or value
    question: Can I change just the type of a work type modifier?
  - id: WorkTypeModifiers_QueryEntityInformation
    intent: Get the work type modifiers entity information
    question: What does the entity information for work type modifiers describe?
  phrasing_ops: 10
  slug: kaseya-worktypemodifiers-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The ZoneInformationApiIntegration API from Kaseya — 1 operation(s) for zoneinformationapiintegration.
  name: Kaseya Zone Information API Integration API
  phrasing_intents:
  - id: ZoneInformationApiIntegration_QueryZoneInformation
    intent: Get zone information for an integration user
    question: Which zone does a given API integration user belong to?
  phrasing_ops: 1
  slug: kaseya-zoneinformationapiintegration-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Account Codes API from Kaseya — 1 operation(s) for account codes.
  name: Kaseya Account Codes API
  phrasing_intents:
  - id: GetAccountCodesLookup
    intent: Look up account codes
    question: What account codes are available for finance?
  phrasing_ops: 1
  slug: kaseya-account-codes-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Account Types API from Kaseya — 1 operation(s) for account types.
  name: Kaseya Account Types API
  phrasing_intents:
  - id: GetAccountTypesLookup
    intent: Look up account types
    question: What account types are available for system users?
  phrasing_ops: 1
  slug: kaseya-account-types-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  conformant_ops: 1
  description: The API Version API from Kaseya — 1 operation(s) for api version.
  name: Kaseya API Version API
  phrasing_intents:
  - id: ApiVersion_ApiVersionInformation
    intent: Get the API version
    question: Which version of the Datto|Autotask PSA API am I connected to?
  phrasing_ops: 1
  slug: kaseya-api-version-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Billing Codes API from Kaseya — 6 operation(s) for billing codes.
  name: Kaseya Billing Codes API
  phrasing_intents:
  - id: BillingCodes_UrlParameterQuery
    intent: Search billing codes by name
    question: How do I find billing codes by name?
  - id: BillingCodes_Query
    intent: Query billing codes with a filter
    question: Can I filter billing codes with a JSON body?
  - id: BillingCodes_QueryItem
    intent: Get one billing code
    question: How do I look up a single billing code by ID?
  - id: BillingCodes_UrlParameterQueryCount
    intent: Count billing codes by name
    question: How many billing codes match a search term?
  - id: BillingCodes_QueryCount
    intent: Count billing codes using a JSON filter
    question: How many billing codes match a filter I post in the request body?
  - id: BillingCodes_QueryEntityInformation
    intent: Get billing code entity information
    question: What does the billing codes entity support in Autotask PSA?
  - id: BillingCodes_QueryFieldDefinitions
    intent: List billing code field definitions
    question: What fields and properties does each billing code record have?
  - id: BillingCodes_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for billing codes
    question: Which custom fields are stored on billing codes?
  phrasing_ops: 8
  slug: kaseya-billing-codes-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: 'The Company: Categories API from Kaseya — 7 operation(s) for company: categories.'
  name: 'Kaseya Company: Categories API'
  phrasing_intents:
  - id: CompanyCategories_UrlParameterQuery
    intent: Search company categories by name
    question: How do I find company categories that match a keyword?
  - id: CompanyCategories_Query
    intent: Search company categories with a POST body
    question: Can I filter company categories with a POST body and include fields?
  - id: CompanyCategories_QueryItem
    intent: Get one company category
    question: How do I look up a single company category by ID?
  - id: CompanyCategories_UrlParameterQueryCount
    intent: Count company categories matching a keyword
    question: How many company categories match a keyword?
  - id: CompanyCategories_QueryCount
    intent: Count company categories
    question: How many company categories are in my PSA?
  - id: CompanyCategories_UpdateEntity
    intent: Replace a company category
    question: How do I overwrite a company category's name and color?
  - id: CompanyCategories_PatchEntity
    intent: Update a company category
    question: How do I change the display color of a company category?
  - id: CompanyCategories_QueryEntityInformation
    intent: Get company category entity information
    question: What is the entity definition for company categories in Autotask?
  phrasing_ops: 10
  slug: kaseya-company-categories-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Company Locations API from Kaseya — 6 operation(s) for company locations.
  name: Kaseya Company Locations API
  phrasing_intents:
  - id: CompanyLocations_UrlParameterQuery
    intent: Search company locations by name
    question: How do I find company locations whose name matches a search term?
  - id: CompanyLocations_Query
    intent: Search company locations with a POST body
    question: Can I filter company locations with a POST request body?
  - id: CompanyLocations_QueryItem
    intent: Get one company location
    question: How do I look up a single company location by ID?
  - id: CompanyLocations_UrlParameterQueryCount
    intent: Count company locations matching a search
    question: How many company locations match a search term?
  - id: CompanyLocations_QueryCount
    intent: Count company locations matching a filter
    question: How many company locations does our Autotask PSA have that match a filter body?
  - id: CompanyLocations_QueryEntityInformation
    intent: Get company locations entity info
    question: What does the company locations entity in PSA look like?
  - id: CompanyLocations_QueryFieldDefinitions
    intent: List standard company location fields
    question: Which built-in fields are available on company locations?
  - id: CompanyLocations_QueryUserDefinedFieldDefinitions
    intent: List custom user-defined company location fields
    question: Which custom user-defined fields exist on company locations?
  phrasing_ops: 8
  slug: kaseya-company-locations-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Company Settings API from Kaseya — 1 operation(s) for company settings.
  name: Kaseya Company Settings API
  phrasing_intents:
  - id: GetCompanySettings
    intent: Get company settings
    question: What are the company's current settings?
  phrasing_ops: 1
  slug: kaseya-company-settings-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Contact Groups API from Kaseya — 7 operation(s) for contact groups.
  name: Kaseya Contact Groups API
  phrasing_intents:
  - id: ContactGroups_UrlParameterQuery
    intent: Search contact groups by name
    question: How do I find contact groups whose name matches a string?
  - id: ContactGroups_Query
    intent: Search contact groups with a POST body
    question: Can I filter contact groups with a POST body instead of URL parameters?
  - id: ContactGroups_QueryItem
    intent: Get a contact group
    question: How do I look up one contact group by ID?
  - id: ContactGroups_DeleteEntity
    intent: Delete a contact group
    question: How do I delete a contact group?
  - id: ContactGroups_UrlParameterQueryCount
    intent: Count contact groups matching a search
    question: How many contact groups match a search string?
  - id: ContactGroups_QueryCount
    intent: Count contact groups using a POST filter
    question: What's the total number of contact groups in Autotask PSA?
  - id: ContactGroups_UpdateEntity
    intent: Replace a contact group
    question: How do I rename a contact group or change its active status?
  - id: ContactGroups_CreateEntity
    intent: Create a contact group
    question: How do I create a new contact group?
  phrasing_ops: 12
  slug: kaseya-contact-groups-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Custom Fields API from Kaseya — 3 operation(s) for custom fields.
  name: Kaseya Custom Fields API
  phrasing_intents:
  - id: GetCustomFieldsMetaData
    intent: Get metadata for a custom field module
    question: What custom fields are defined for a given module?
  - id: GetCustomFieldsData
    intent: Get custom field values for an object
    question: What custom field values are set on a particular record?
  - id: PutCustomFieldData
    intent: Set a custom field value on an entity
    question: How do I set a custom field value on a record?
  phrasing_ops: 3
  slug: kaseya-custom-fields-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Document Attachments API from Kaseya — 5 operation(s) for document attachments.
  name: Kaseya Document Attachments API
  phrasing_intents:
  - id: DocumentAttachments_QueryEntityInformation
    intent: Get document attachment entity information
    question: What does the document attachments entity support in Autotask?
  - id: DocumentAttachments_QueryFieldDefinitions
    intent: List document attachment field definitions
    question: What field definitions exist on document attachments?
  - id: DocumentAttachments_UrlParameterQuery
    intent: Search document attachments by text
    question: How do I find document attachments by a keyword?
  - id: DocumentAttachments_Query
    intent: Query document attachments with a body filter
    question: Can I filter document attachments with a JSON body?
  - id: DocumentAttachments_QueryItem
    intent: Get one document attachment
    question: How do I look up a single document attachment?
  - id: DocumentAttachments_UrlParameterQueryCount
    intent: Count document attachments by text
    question: How many document attachments match a keyword?
  - id: DocumentAttachments_QueryCount
    intent: Count document attachments matching a filter
    question: How many documents are attached to an entity?
  phrasing_ops: 7
  slug: kaseya-document-attachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Document Categories API from Kaseya — 7 operation(s) for document categories.
  name: Kaseya Document Categories API
  phrasing_intents:
  - id: DocumentCategories_UrlParameterQuery
    intent: Search document categories by name
    question: How do I find document categories whose name matches a keyword?
  - id: DocumentCategories_Query
    intent: Search document categories with a POST body
    question: Can I send a full filter and include fields in a POST body to search document categories?
  - id: DocumentCategories_QueryItem
    intent: Get a document category
    question: How do I look up one document category by its ID?
  - id: DocumentCategories_DeleteEntity
    intent: Delete a document category
    question: How do I delete a document category?
  - id: DocumentCategories_UrlParameterQueryCount
    intent: Count document categories matching a keyword
    question: How many document categories match a given keyword?
  - id: DocumentCategories_QueryCount
    intent: Count document categories with a filter body
    question: How many document categories in my PSA pass a filter I send in a POST body?
  - id: DocumentCategories_UpdateEntity
    intent: Replace a document category
    question: How do I fully replace a document category's name and parent?
  - id: DocumentCategories_CreateEntity
    intent: Create a document category
    question: How do I add a new document category?
  phrasing_ops: 12
  slug: kaseya-document-categories-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Email Templates API from Kaseya — 1 operation(s) for email templates.
  name: Kaseya Email Templates API
  phrasing_intents:
  - id: GetEmailTemplateLookups
    intent: Look up email templates in a category
    question: What email templates are available in a given category?
  phrasing_ops: 1
  slug: kaseya-email-templates-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Event Logs API from Kaseya — 1 operation(s) for event logs.
  name: Kaseya Event Logs API
  phrasing_intents:
  - id: PostEventLog
    intent: Log an event
    question: How do I record an event in the BMS event log?
  phrasing_ops: 1
  slug: kaseya-event-logs-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Expense Items API from Kaseya — 6 operation(s) for expense items.
  name: Kaseya Expense Items API
  phrasing_intents:
  - id: ExpenseItems_UrlParameterQuery
    intent: Search expense items by keyword
    question: How do I find expense items matching a keyword?
  - id: ExpenseItems_Query
    intent: Query expense items with a filter
    question: Can I filter expense items with a filter expression?
  - id: ExpenseItems_QueryItem
    intent: Get an expense item
    question: How do I look up one expense item by ID?
  - id: ExpenseItems_UrlParameterQueryCount
    intent: Count expense items matching a keyword
    question: How many expense items match a keyword?
  - id: ExpenseItems_QueryCount
    intent: Count expense items using a JSON filter query
    question: How many expense items match a structured JSON filter query?
  - id: ExpenseItems_QueryEntityInformation
    intent: Get expense item entity information
    question: What fields and relationships does the expense item entity have?
  - id: ExpenseItems_QueryFieldDefinitions
    intent: Get expense item field definitions
    question: Which fields are defined on expense items?
  - id: ExpenseItems_QueryUserDefinedFieldDefinitions
    intent: Get user defined field definitions for expense items
    question: What user defined fields exist on expense items?
  phrasing_ops: 8
  slug: kaseya-expense-items-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Expense Reports API from Kaseya — 7 operation(s) for expense reports.
  name: Kaseya Expense Reports API
  phrasing_intents:
  - id: ExpenseReports_UrlParameterQuery
    intent: Search expense reports with a GET query
    question: How do I search expense reports by a keyword with a GET request?
  - id: ExpenseReports_Query
    intent: Search expense reports with a POST body
    question: Can I search expense reports by filter and include fields in a POST body?
  - id: ExpenseReports_QueryItem
    intent: Get one expense report
    question: How do I look up a single expense report by ID?
  - id: ExpenseReports_UrlParameterQueryCount
    intent: Count expense reports with a GET query
    question: How many expense reports match a search string?
  - id: ExpenseReports_QueryCount
    intent: Count expense reports with a POST body
    question: Can I count expense reports that match a filter in a POST body?
  - id: ExpenseReports_UpdateEntity
    intent: Update an expense report
    question: How do I approve an expense report and set its status?
  - id: ExpenseReports_CreateEntity
    intent: Create an expense report
    question: How do I submit a new expense report for a week?
  - id: ExpenseReports_PatchEntity
    intent: Patch an expense report
    question: Can I partially update an expense report's amount due?
  phrasing_ops: 11
  slug: kaseya-expense-reports-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Expense Types API from Kaseya — 1 operation(s) for expense types.
  name: Kaseya Expense Types API
  phrasing_intents:
  - id: GetExpenseTypeLookups
    intent: List expense types
    question: What expense types can I use for expense reports?
  phrasing_ops: 1
  slug: kaseya-expense-types-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Inventory Items API from Kaseya — 7 operation(s) for inventory items.
  name: Kaseya Inventory Items API
  phrasing_intents:
  - id: InventoryItems_UrlParameterQuery
    intent: Search inventory items by text
    question: How do I search inventory items by a keyword?
  - id: InventoryItems_Query
    intent: Query inventory items with a filter
    question: Can I filter inventory items with a query body?
  - id: InventoryItems_QueryItem
    intent: Get one inventory item
    question: How do I look up a single inventory item by ID?
  - id: InventoryItems_UrlParameterQueryCount
    intent: Count inventory items by text
    question: How many inventory items match a keyword?
  - id: InventoryItems_QueryCount
    intent: Count inventory items matching a filter
    question: How many inventory items satisfy a structured filter in Autotask PSA?
  - id: InventoryItems_UpdateEntity
    intent: Replace an inventory item record
    question: How do I fully replace an inventory item's quantity on hand?
  - id: InventoryItems_CreateEntity
    intent: Create an inventory item
    question: How do I add a new inventory item?
  - id: InventoryItems_PatchEntity
    intent: Change fields of an inventory item
    question: How do I change the bin of an existing inventory item?
  phrasing_ops: 11
  slug: kaseya-inventory-items-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Inventory Locations API from Kaseya — 7 operation(s) for inventory locations.
  name: Kaseya Inventory Locations API
  phrasing_intents:
  - id: InventoryLocations_UrlParameterQuery
    intent: Search inventory locations by name
    question: How do I find an inventory location by its name?
  - id: InventoryLocations_Query
    intent: Search inventory locations with a POST body
    question: Can I filter inventory locations with a POST body?
  - id: InventoryLocations_QueryItem
    intent: Get one inventory location
    question: How do I look up a single inventory location by ID?
  - id: InventoryLocations_UrlParameterQueryCount
    intent: Count inventory locations matching a name
    question: How many inventory locations match a name?
  - id: InventoryLocations_QueryCount
    intent: Count inventory locations using a filter body
    question: How many inventory locations satisfy a filter I send in the request body?
  - id: InventoryLocations_UpdateEntity
    intent: Replace an inventory location
    question: How do I overwrite an entire inventory location record?
  - id: InventoryLocations_CreateEntity
    intent: Create an inventory location
    question: How do I add a new inventory location?
  - id: InventoryLocations_PatchEntity
    intent: Change fields on an inventory location
    question: How do I deactivate an inventory location without deleting it?
  phrasing_ops: 11
  slug: kaseya-inventory-locations-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Inventory Products API from Kaseya — 7 operation(s) for inventory products.
  name: Kaseya Inventory Products API
  phrasing_intents:
  - id: InventoryProducts_UrlParameterQuery
    intent: Search inventory products by text
    question: How do I find inventory products whose name or description matches a keyword?
  - id: InventoryProducts_Query
    intent: Search inventory products with a POST body
    question: Can I filter inventory products with a JSON body instead of query parameters?
  - id: InventoryProducts_QueryItem
    intent: Get one inventory product
    question: How do I look up a single inventory product by ID?
  - id: InventoryProducts_DeleteEntity
    intent: Delete an inventory product
    question: How do I remove an inventory product?
  - id: InventoryProducts_UrlParameterQueryCount
    intent: Count inventory products matching text
    question: How many inventory products match a keyword?
  - id: InventoryProducts_QueryCount
    intent: Count inventory products using a JSON body filter
    question: How many inventory products match a filter I send in a POST body?
  - id: InventoryProducts_UpdateEntity
    intent: Replace an inventory product record
    question: How do I fully replace an inventory product's details?
  - id: InventoryProducts_CreateEntity
    intent: Create an inventory product
    question: How do I add a new product to the inventory?
  phrasing_ops: 12
  slug: kaseya-inventory-products-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Invoice Templates API from Kaseya — 6 operation(s) for invoice templates.
  name: Kaseya Invoice Templates API
  phrasing_intents:
  - id: InvoiceTemplates_UrlParameterQuery
    intent: Search invoice templates by name
    question: Can I find an invoice template by its name?
  - id: InvoiceTemplates_Query
    intent: Query invoice templates with a filter
    question: Can I filter invoice templates by a condition?
  - id: InvoiceTemplates_QueryItem
    intent: Get one invoice template
    question: Can I fetch a single invoice template by its ID?
  - id: InvoiceTemplates_UrlParameterQueryCount
    intent: Count invoice templates matching a search
    question: How many invoice templates match a search term?
  - id: InvoiceTemplates_QueryCount
    intent: Count invoice templates with a filter
    question: How many invoice templates exist in our Datto Autotask PSA account?
  - id: InvoiceTemplates_QueryEntityInformation
    intent: Get invoice template entity info
    question: What does the invoice template entity support in terms of its general metadata?
  - id: InvoiceTemplates_QueryFieldDefinitions
    intent: Get invoice template field definitions
    question: Which fields make up an invoice template?
  - id: InvoiceTemplates_QueryUserDefinedFieldDefinitions
    intent: Get user-defined field definitions for invoice templates
    question: What user-defined fields are set up on invoice templates?
  phrasing_ops: 8
  slug: kaseya-invoice-templates-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Issue Types API from Kaseya — 2 operation(s) for issue types.
  name: Kaseya Issue Types API
  phrasing_intents:
  - id: GetIssueTypeLookups
    intent: Look up issue types
    question: What issue types are available for tickets?
  - id: GetIssueSubTypeLookups
    intent: Look up issue subtypes for an issue type
    question: What subtypes exist for a given issue type?
  phrasing_ops: 2
  slug: kaseya-issue-types-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Job Title API from Kaseya — 1 operation(s) for job title.
  name: Kaseya Job Title API
  phrasing_intents:
  - id: GetJobTitlesLookup
    intent: Look up job titles
    question: What job titles are available for HR?
  phrasing_ops: 1
  slug: kaseya-job-title-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Knowledge Base Articles API from Kaseya — 6 operation(s) for knowledge base articles.
  name: Kaseya Knowledge Base Articles API
  phrasing_intents:
  - id: KnowledgeBaseArticles_UrlParameterQuery
    intent: Search knowledge base articles by keyword
    question: How do I find knowledge base articles about a given topic?
  - id: KnowledgeBaseArticles_Query
    intent: Search knowledge base articles with a POST body
    question: Can I send a complex filter to search knowledge base articles in a POST body?
  - id: KnowledgeBaseArticles_QueryItem
    intent: Get one knowledge base article
    question: How do I read a single knowledge base article by ID?
  - id: KnowledgeBaseArticles_UrlParameterQueryCount
    intent: Count knowledge base articles matching a keyword
    question: How many knowledge base articles exist about a given topic?
  - id: KnowledgeBaseArticles_QueryCount
    intent: Count knowledge base articles with a POST body
    question: Can I count knowledge base articles using a filter in a POST body?
  - id: KnowledgeBaseArticles_QueryEntityInformation
    intent: Get knowledge base article entity information
    question: What fields does the knowledge base article entity have?
  - id: KnowledgeBaseArticles_QueryFieldDefinitions
    intent: List knowledge base article fields
    question: What fields are defined on knowledge base articles?
  - id: KnowledgeBaseArticles_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on knowledge base articles
    question: Which user-defined fields exist on knowledge base articles?
  phrasing_ops: 8
  slug: kaseya-knowledge-base-articles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Knowledge Base Categories API from Kaseya — 7 operation(s) for knowledge base categories.
  name: Kaseya Knowledge Base Categories API
  phrasing_intents:
  - id: KnowledgeBaseCategories_UrlParameterQuery
    intent: Search knowledge base categories by name
    question: How do I find knowledge base categories whose name contains a keyword?
  - id: KnowledgeBaseCategories_Query
    intent: Query knowledge base categories with a POST body
    question: Can I filter knowledge base categories using a POST body query?
  - id: KnowledgeBaseCategories_QueryItem
    intent: Get a knowledge base category
    question: How do I look up one article category in the knowledge base?
  - id: KnowledgeBaseCategories_DeleteEntity
    intent: Delete a knowledge base category
    question: How do I delete a knowledge base category?
  - id: KnowledgeBaseCategories_UrlParameterQueryCount
    intent: Count knowledge base categories matching a search
    question: How many knowledge base categories match a keyword?
  - id: KnowledgeBaseCategories_QueryCount
    intent: Count knowledge base categories by filter
    question: How many article categories are in the knowledge base?
  - id: KnowledgeBaseCategories_UpdateEntity
    intent: Replace a knowledge base category
    question: How do I rename a knowledge base category?
  - id: KnowledgeBaseCategories_CreateEntity
    intent: Create a knowledge base category
    question: How do I add a new category to the knowledge base?
  phrasing_ops: 12
  slug: kaseya-knowledge-base-categories-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Notification History API from Kaseya — 6 operation(s) for notification history.
  name: Kaseya Notification History API
  phrasing_intents:
  - id: NotificationHistory_UrlParameterQuery
    intent: Find notification history records by search
    question: How do I search the notification history for a keyword?
  - id: NotificationHistory_Query
    intent: Query notification history with a filter
    question: Can I filter notification history records with a POST body?
  - id: NotificationHistory_QueryItem
    intent: Get one notification history record
    question: How do I look up a single notification history record by id?
  - id: NotificationHistory_UrlParameterQueryCount
    intent: Count notification history records by search
    question: How many notification history records match a search term?
  - id: NotificationHistory_QueryCount
    intent: Count notification history records by filter
    question: How can I tally notification history entries that match a filter body?
  - id: NotificationHistory_QueryEntityInformation
    intent: Get the notification history entity definition
    question: What does the notification history entity information describe?
  - id: NotificationHistory_QueryFieldDefinitions
    intent: List notification history field definitions
    question: Which fields make up a notification history record?
  - id: NotificationHistory_QueryUserDefinedFieldDefinitions
    intent: List notification history user-defined fields
    question: What custom fields have been added to notification history?
  phrasing_ops: 8
  slug: kaseya-notification-history-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Payment Terms API from Kaseya — 7 operation(s) for payment terms.
  name: Kaseya Payment Terms API
  phrasing_intents:
  - id: PaymentTerms_UrlParameterQuery
    intent: Search payment terms by name
    question: How do I find a payment term by its name?
  - id: PaymentTerms_Query
    intent: Query payment terms with a filter
    question: Can I filter payment terms and include only certain fields?
  - id: PaymentTerms_QueryItem
    intent: Get one payment term
    question: What are the details of a single payment term?
  - id: PaymentTerms_UrlParameterQueryCount
    intent: Count payment terms by name
    question: How many payment terms exist with a given name?
  - id: PaymentTerms_QueryCount
    intent: Count payment terms with a body filter
    question: How many payment terms exist in my PSA account right now?
  - id: PaymentTerms_UpdateEntity
    intent: Replace a payment term
    question: How do I fully replace an existing payment term?
  - id: PaymentTerms_CreateEntity
    intent: Create a payment term
    question: How do I add a new payment term?
  - id: PaymentTerms_PatchEntity
    intent: Change some fields of a payment term
    question: Can I change just the due days on a payment term?
  phrasing_ops: 11
  slug: kaseya-payment-terms-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Project Statuses API from Kaseya — 5 operation(s) for project statuses.
  name: Kaseya Project Statuses API
  phrasing_intents:
  - id: GetProjectStatusesList
    intent: List project statuses
    question: What project statuses are defined in BMS?
  - id: GetProjectStatus
    intent: Get a project status
    question: How do I look up one project status by id?
  - id: DeleteProjectStatus
    intent: Delete a project status
    question: How do I remove a project status I no longer use?
  - id: PutProjectStatus
    intent: Update a project status
    question: How do I rename an existing project status?
  - id: PostProjectStatus
    intent: Create a project status
    question: How do I add a new status to the project status list?
  - id: GetProjectStatusesLookup
    intent: Get a lookup of project statuses
    question: Which project status ids can I use when creating a project?
  - id: PutProjectStatusOrder
    intent: Reorder a project status
    question: How do I change the order of a project status?
  phrasing_ops: 7
  slug: kaseya-project-statuses-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Purchase Orders API from Kaseya — 7 operation(s) for purchase orders.
  name: Kaseya Purchase Orders API
  phrasing_intents:
  - id: PurchaseOrders_UrlParameterQuery
    intent: Search purchase orders with a GET query
    question: How do I find purchase orders by a search term using a URL query?
  - id: PurchaseOrders_Query
    intent: Search purchase orders with a POST body
    question: Can I filter purchase orders with a JSON body in a POST request?
  - id: PurchaseOrders_QueryItem
    intent: Get one purchase order
    question: How do I look up a single purchase order by its ID?
  - id: PurchaseOrders_UrlParameterQueryCount
    intent: Count purchase orders with a GET query
    question: How many purchase orders match a search term using a URL query?
  - id: PurchaseOrders_QueryCount
    intent: Count purchase orders using a JSON filter
    question: What's the number of purchase orders that match a JSON filter body?
  - id: PurchaseOrders_UpdateEntity
    intent: Replace a purchase order
    question: How do I fully replace a purchase order's details?
  - id: PurchaseOrders_CreateEntity
    intent: Create a purchase order
    question: How do I create a new purchase order for a vendor?
  - id: PurchaseOrders_PatchEntity
    intent: Partially update a purchase order
    question: Can I change just the status of a purchase order without resending it?
  phrasing_ops: 11
  slug: kaseya-purchase-orders-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Quote Items API from Kaseya — 6 operation(s) for quote items.
  name: Kaseya Quote Items API
  phrasing_intents:
  - id: QuoteItems_UrlParameterQuery
    intent: Search quote items with a URL query
    question: How do I search quote items by a text query?
  - id: QuoteItems_Query
    intent: Search quote items with a POST body
    question: Can I search quote items with a filter in a POST body?
  - id: QuoteItems_QueryItem
    intent: Get one quote item
    question: How do I look up a single quote item by ID?
  - id: QuoteItems_UrlParameterQueryCount
    intent: Count quote items with a URL query
    question: How many quote items match a keyword?
  - id: QuoteItems_QueryCount
    intent: Count quote items matching a filter body
    question: How many quote line items match a JSON filter I post in the request body?
  - id: QuoteItems_QueryEntityInformation
    intent: Get information about the quote items entity
    question: What capabilities does the quote items entity support?
  - id: QuoteItems_QueryFieldDefinitions
    intent: Get standard field definitions for quote items
    question: What standard fields are there on each quote line item?
  - id: QuoteItems_QueryUserDefinedFieldDefinitions
    intent: Get user defined field definitions for quote items
    question: Which user-defined fields exist on quote items?
  phrasing_ops: 8
  slug: kaseya-quote-items-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Quote Templates API from Kaseya — 6 operation(s) for quote templates.
  name: Kaseya Quote Templates API
  phrasing_intents:
  - id: QuoteTemplates_UrlParameterQuery
    intent: Search quote templates by name
    question: How do I find quote templates that match a name?
  - id: QuoteTemplates_Query
    intent: Search quote templates with a POST body
    question: Can I filter quote templates with a POST body and a filter expression?
  - id: QuoteTemplates_QueryItem
    intent: Get one quote template
    question: How do I look up a single quote template by ID?
  - id: QuoteTemplates_UrlParameterQueryCount
    intent: Count quote templates matching a name
    question: How many quote templates match a given name?
  - id: QuoteTemplates_QueryCount
    intent: Count quote templates
    question: What's the total number of quote templates in my PSA?
  - id: QuoteTemplates_QueryEntityInformation
    intent: Get quote template entity information
    question: What does the quote template entity metadata look like in my PSA?
  - id: QuoteTemplates_QueryFieldDefinitions
    intent: List quote template fields
    question: Which fields can I set on a quote template?
  - id: QuoteTemplates_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields for quote templates
    question: What custom fields have been added to quote templates?
  phrasing_ops: 8
  slug: kaseya-quote-templates-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Resource Roles API from Kaseya — 6 operation(s) for resource roles.
  name: Kaseya Resource Roles API
  phrasing_intents:
  - id: ResourceRoles_UrlParameterQuery
    intent: Search resource roles by name
    question: How do I find a resource role by its name?
  - id: ResourceRoles_Query
    intent: Search resource roles with a POST body
    question: Can I send a complex filter for resource roles in a POST body?
  - id: ResourceRoles_QueryItem
    intent: Get a resource role by ID
    question: How do I look up one resource role by its ID?
  - id: ResourceRoles_UrlParameterQueryCount
    intent: Count resource roles matching a name
    question: How many resource roles match a given name?
  - id: ResourceRoles_QueryCount
    intent: Count resource roles using a POST filter body
    question: How many resource roles match a complex filter sent in a POST body?
  - id: ResourceRoles_QueryEntityInformation
    intent: Get information about the resource roles entity
    question: What is the resource roles entity in the account?
  - id: ResourceRoles_QueryFieldDefinitions
    intent: List fields on the resource roles entity
    question: What fields does the resource roles entity support?
  - id: ResourceRoles_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on resource roles
    question: What user-defined fields exist on resource roles?
  phrasing_ops: 8
  slug: kaseya-resource-roles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Sales Orders API from Kaseya — 7 operation(s) for sales orders.
  name: Kaseya Sales Orders API
  phrasing_intents:
  - id: SalesOrders_UrlParameterQuery
    intent: Search sales orders with a URL query
    question: How do I find sales orders matching a search term using a URL query?
  - id: SalesOrders_Query
    intent: Search sales orders with a POST body
    question: Can I search sales orders with a complex filter sent in a POST body?
  - id: SalesOrders_QueryItem
    intent: Get one sales order
    question: How do I look up a single sales order by its ID?
  - id: SalesOrders_UrlParameterQueryCount
    intent: Count sales orders with a URL query
    question: How many sales orders match a search term in the URL?
  - id: SalesOrders_QueryCount
    intent: Count sales orders using a filter
    question: How many sales orders match a structured filter I send in a POST body?
  - id: SalesOrders_UpdateEntity
    intent: Replace a sales order
    question: How do I overwrite a sales order's full record?
  - id: SalesOrders_PatchEntity
    intent: Change fields on a sales order
    question: Can I change just the billing address on a sales order?
  - id: SalesOrders_QueryEntityInformation
    intent: Get sales order entity information
    question: What does the sales orders entity information say about what I can do with sales orders?
  phrasing_ops: 10
  slug: kaseya-sales-orders-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Scheduler/Jobs API from Kaseya — 1 operation(s) for scheduler/jobs.
  name: Kaseya Scheduler/Jobs API
  phrasing_intents:
  - id: GetSchedulerJobStatus
    intent: Check a scheduled job's status
    question: Has my scheduled job finished?
  phrasing_ops: 1
  slug: kaseya-scheduler-jobs-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Security/Roles API from Kaseya — 1 operation(s) for security/roles.
  name: Kaseya Security/Roles API
  phrasing_intents:
  - id: GetSecurityRolesLookup
    intent: Look up security roles
    question: What security roles are available in BMS?
  phrasing_ops: 1
  slug: kaseya-security-roles-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Shipping Types API from Kaseya — 6 operation(s) for shipping types.
  name: Kaseya Shipping Types API
  phrasing_intents:
  - id: ShippingTypes_UrlParameterQuery
    intent: Search shipping types by name
    question: How do I find a shipping type by its name?
  - id: ShippingTypes_Query
    intent: Search shipping types with a filter
    question: Can I filter shipping types with a complex filter expression?
  - id: ShippingTypes_QueryItem
    intent: Get one shipping type
    question: How do I look up a single shipping type by ID?
  - id: ShippingTypes_UrlParameterQueryCount
    intent: Count shipping types by name
    question: How many shipping types match a name?
  - id: ShippingTypes_QueryCount
    intent: Count shipping types with a JSON body query
    question: How many shipping types are configured in my Autotask account?
  - id: ShippingTypes_QueryEntityInformation
    intent: Get the shipping type entity information
    question: What does the shipping types entity information describe?
  - id: ShippingTypes_QueryFieldDefinitions
    intent: List the standard fields on shipping types
    question: What are the standard fields on shipping types?
  - id: ShippingTypes_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on shipping types
    question: What custom fields have been added to shipping types?
  phrasing_ops: 8
  slug: kaseya-shipping-types-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Tag Groups API from Kaseya — 7 operation(s) for tag groups.
  name: Kaseya Tag Groups API
  phrasing_intents:
  - id: TagGroups_UrlParameterQuery
    intent: Search tag groups by text
    question: How do I find tag groups that match a search phrase?
  - id: TagGroups_Query
    intent: Search tag groups with a POST body
    question: Can I send a complex filter for tag groups in a POST body?
  - id: TagGroups_QueryItem
    intent: Get a tag group
    question: How do I look up one tag group by ID?
  - id: TagGroups_DeleteEntity
    intent: Delete a tag group
    question: How do I delete a tag group?
  - id: TagGroups_UrlParameterQueryCount
    intent: Count tag groups matching text
    question: How many tag groups match a search phrase?
  - id: TagGroups_QueryCount
    intent: Count tag groups with a filter
    question: What's the total number of tag groups that pass a filter I define?
  - id: TagGroups_UpdateEntity
    intent: Replace a tag group
    question: How do I overwrite a tag group's label and color?
  - id: TagGroups_CreateEntity
    intent: Create a tag group
    question: How do I create a new tag group?
  phrasing_ops: 12
  slug: kaseya-tag-groups-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Task Attachments API from Kaseya — 5 operation(s) for task attachments.
  name: Kaseya Task Attachments API
  phrasing_intents:
  - id: TaskAttachments_QueryEntityInformation
    intent: Get task attachment entity information
    question: Which fields and relationships does the task attachments entity support?
  - id: TaskAttachments_QueryFieldDefinitions
    intent: Get task attachment field definitions
    question: What field definitions are available for task attachments?
  - id: TaskAttachments_UrlParameterQuery
    intent: Search task attachments by keyword
    question: How do I find task attachments that mention a keyword?
  - id: TaskAttachments_Query
    intent: Search task attachments
    question: Can I find the files attached to a task?
  - id: TaskAttachments_QueryItem
    intent: Get one task attachment
    question: How do I fetch a single task attachment by ID?
  - id: TaskAttachments_UrlParameterQueryCount
    intent: Count task attachments by keyword
    question: How many task attachments mention a keyword?
  - id: TaskAttachments_QueryCount
    intent: Count task attachments with a body filter
    question: Can I count task attachments using a JSON body filter?
  phrasing_ops: 7
  slug: kaseya-task-attachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Tax Categories API from Kaseya — 7 operation(s) for tax categories.
  name: Kaseya Tax Categories API
  slug: kaseya-tax-categories-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Tax Regions API from Kaseya — 7 operation(s) for tax regions.
  name: Kaseya Tax Regions API
  phrasing_intents:
  - id: TaxRegions_UrlParameterQuery
    intent: Search tax regions by name
    question: How do I find a tax region by its name?
  - id: TaxRegions_Query
    intent: Query tax regions with a filter
    question: Can I filter tax regions by a condition?
  - id: TaxRegions_QueryItem
    intent: Get one tax region
    question: How do I look up a single tax region by ID?
  - id: TaxRegions_UrlParameterQueryCount
    intent: Count tax regions matching a search
    question: How many tax regions match a name search?
  - id: TaxRegions_QueryCount
    intent: Count tax regions matching a filter
    question: How many tax regions are configured in Autotask?
  - id: TaxRegions_UpdateEntity
    intent: Replace a tax region
    question: How do I fully replace a tax region's name?
  - id: TaxRegions_CreateEntity
    intent: Create a tax region
    question: How do I add a new tax region?
  - id: TaxRegions_PatchEntity
    intent: Partially update a tax region
    question: Can I rename an existing tax region without resending the whole record?
  phrasing_ops: 11
  slug: kaseya-tax-regions-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Teams channel API from Kaseya — 6 operation(s) for teams channel.
  name: Kaseya Teams channel API
  phrasing_intents:
  - id: GetTeamsChannelsList
    intent: List Teams channels
    question: Which Teams channels are configured in my BMS instance?
  - id: GetTeamsChannel
    intent: Get a Teams channel
    question: What are the settings of one Teams channel?
  - id: PutTeamsChannel
    intent: Update a Teams channel
    question: How do I change the webhook URL on a Teams channel?
  - id: DeleteTeamsChannel
    intent: Delete a Teams channel
    question: How do I remove a Teams channel?
  - id: PostTeamsChannel
    intent: Create a Teams channel
    question: How do I add a new Teams channel for notifications?
  - id: PatchTeamsChannel
    intent: Enable or disable Teams channels
    question: Can I turn off several Teams channels without deleting them?
  - id: DeleteTeamsChannels
    intent: Delete several Teams channels
    question: Can I delete multiple Teams channels at once?
  - id: GetTeamsChannelLookup
    intent: Look up Teams channels by name
    question: Which Teams channel has a given name?
  phrasing_ops: 10
  slug: kaseya-teams-channel-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Ticket Attachments API from Kaseya — 5 operation(s) for ticket attachments.
  name: Kaseya Ticket Attachments API
  phrasing_intents:
  - id: TicketAttachments_QueryEntityInformation
    intent: Get the ticket attachments entity definition
    question: What fields does the ticket attachments entity have?
  - id: TicketAttachments_QueryFieldDefinitions
    intent: Get the field definitions for ticket attachments
    question: Which fields can I filter ticket attachments on?
  - id: TicketAttachments_UrlParameterQuery
    intent: Search ticket attachments by keyword
    question: How do I find attachments on tickets by keyword?
  - id: TicketAttachments_Query
    intent: Query ticket attachments
    question: How do I find the files attached to a technician ticket?
  - id: TicketAttachments_QueryItem
    intent: Get one ticket attachment
    question: How do I fetch a single ticket attachment by ID?
  - id: TicketAttachments_UrlParameterQueryCount
    intent: Count ticket attachments by keyword
    question: How many attachments match a keyword search?
  - id: TicketAttachments_QueryCount
    intent: Count ticket attachments with a POST query body
    question: How many ticket attachments match a filter I send in a request body?
  phrasing_ops: 7
  slug: kaseya-ticket-attachments-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Time Entries API from Kaseya — 7 operation(s) for time entries.
  name: Kaseya Time Entries API
  phrasing_intents:
  - id: TimeEntries_UrlParameterQuery
    intent: Search time entries with a URL query
    question: How do I search time entries by a text query in the URL?
  - id: TimeEntries_Query
    intent: Search time entries with a POST body
    question: Can I search time entries with a JSON body filter?
  - id: TimeEntries_QueryItem
    intent: Get a time entry
    question: How do I look up one time entry by its ID?
  - id: TimeEntries_DeleteEntity
    intent: Delete a time entry
    question: How do I delete a time entry?
  - id: TimeEntries_UrlParameterQueryCount
    intent: Count time entries with a URL query
    question: How many time entries match a keyword in the URL?
  - id: TimeEntries_QueryCount
    intent: Count time entries using a JSON body filter
    question: How many time entries match a filter I send in a JSON body?
  - id: TimeEntries_UpdateEntity
    intent: Replace a time entry
    question: How do I fully replace a time entry's hours and billing code?
  - id: TimeEntries_CreateEntity
    intent: Create a time entry
    question: How do I log a new time entry for a ticket?
  phrasing_ops: 12
  slug: kaseya-time-entries-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Time Logs API from Kaseya — 1 operation(s) for time logs.
  name: Kaseya Time Logs API
  phrasing_intents:
  - id: GetAllTimeLogs
    intent: List time logs
    question: How do I pull time logs for a project or ticket?
  phrasing_ops: 1
  slug: kaseya-time-logs-api
- baseURL: https://webservices2.autotask.net/ATServicesRest
  baseurl_source: declared
  description: The Time Off Requests API from Kaseya — 6 operation(s) for time off requests.
  name: Kaseya Time Off Requests API
  phrasing_intents:
  - id: TimeOffRequests_UrlParameterQuery
    intent: Search time off requests with a GET query
    question: Can I search time off requests with a simple URL parameter?
  - id: TimeOffRequests_Query
    intent: Search time off requests with a POST body
    question: Can I send a filter as a JSON body to search time off requests?
  - id: TimeOffRequests_QueryItem
    intent: Get one time off request
    question: Can I look up a single time off request by ID?
  - id: TimeOffRequests_UrlParameterQueryCount
    intent: Count time off requests with a GET query
    question: How many time off requests match a search term?
  - id: TimeOffRequests_QueryCount
    intent: Count time off requests with a JSON filter
    question: How many time off requests are there for a given employee or date range?
  - id: TimeOffRequests_QueryEntityInformation
    intent: Describe the time off request entity
    question: What does the time off request entity support in this API?
  - id: TimeOffRequests_QueryFieldDefinitions
    intent: List standard fields on time off requests
    question: Which standard fields exist on a time off request?
  - id: TimeOffRequests_QueryUserDefinedFieldDefinitions
    intent: List user-defined fields on time off requests
    question: What custom fields have been added to time off requests?
  phrasing_ops: 8
  slug: kaseya-time-off-requests-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Webhook Configuration API from Kaseya — 4 operation(s) for webhook configuration.
  name: Kaseya Webhook Configuration API
  phrasing_intents:
  - id: GetWebhookConfigurationsList
    intent: List webhook configurations
    question: Which webhooks are configured in BMS?
  - id: GetWebhookConfiguration
    intent: Get a webhook configuration
    question: What URL and events does a specific webhook send to?
  - id: PutWebhookConfiguration
    intent: Update a webhook configuration
    question: How do I change the URL a webhook posts to?
  - id: DeleteWebhookConfiguration
    intent: Delete a webhook configuration
    question: How do I remove a webhook I no longer need?
  - id: PostWebhookConfiguration
    intent: Create a webhook configuration
    question: How do I start receiving BMS events at my own URL?
  - id: DeleteWebhooks
    intent: Delete several webhook configurations
    question: How do I remove a batch of webhooks at once?
  - id: PatchWebhooks
    intent: Enable or disable several webhooks
    question: How do I pause a batch of webhooks without deleting them?
  - id: GetWebhookEventsLookup
    intent: List webhook event types
    question: Which event types can I subscribe a webhook to?
  phrasing_ops: 8
  slug: kaseya-webhook-configuration-api
- baseURL: https://api.bms.kaseya.com
  baseurl_source: declared
  description: The Work Types API from Kaseya — 1 operation(s) for work types.
  name: Kaseya Work Types API
  phrasing_intents:
  - id: GetWorkTypeLookups
    intent: Get work type lookups
    question: What work type codes and descriptions are available for ticketing?
  phrasing_ops: 1
  slug: kaseya-work-types-api
artifact_total: 503
asyncapis:
- description: ''
  name: Kaseya Webhooks
  slug: kaseya-webhooks
collections:
- collection_type: open
  name: Datto|Autotask PSA Rest API
  slug: open-kaseya-autotask-psa-openapi-original
- collection_type: open
  name: BMS API 2.0
  slug: open-kaseya-bms-openapi-original
- collection_type: open
  name: Datto RMM API
  slug: open-kaseya-datto-rmm-openapi-original
common:
- group: commercial
  href: https://artifacts.apis.io/kaseya/plans/kaseya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaseya-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kaseya/capabilities/kaseya-capability-edges.yml
  title: Kaseya Business Capability Map
  type: CapabilityMap
  url: capabilities/kaseya-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kaseya/overlays/kaseya-bms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kaseya-bms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kaseya/overlays/kaseya-autotask-psa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kaseya-autotask-psa-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kaseya/overlays/kaseya-datto-rmm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kaseya-datto-rmm-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.kaseya.com/
- group: docs
  title: ''
  type: Documentation
  url: https://helpdesk.kaseya.com/hc/en-gb
- group: docs
  title: ''
  type: APIReference
  url: https://api.bms.kaseya.com/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.itglue.kaseya.com/help/Content/1-admin/it-glue-api/getting-started-with-the-it-glue-api.html
- group: operate
  title: ''
  type: Support
  url: https://www.kaseya.com/customer-success/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpdesk.kaseya.com/hc/en-gb
- group: operate
  title: ''
  type: Community
  url: https://community.kaseya.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kaseya.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kaseya
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kaseya.com/request/pricing/
- group: start
  title: ''
  type: Login
  url: https://one.kaseya.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaseya.com/legal/kaseya-master-agreement/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.kaseya.com/legal/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaseya.com/legal/kaseya-privacy-statement/
- group: commercial
  title: ''
  type: Legal
  url: https://www.kaseya.com/legal/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kaseya.com/
- group: auth
  title: ''
  type: Security
  url: https://www.kaseya.com/trust-center/vulnerability-disclosure-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.kaseya.com/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.kaseya.com/trust-center/soc-report/
- group: auth
  href: https://artifacts.apis.io/kaseya/authentication/kaseya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaseya-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kaseya/security/kaseya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaseya-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kaseya/security/kaseya-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kaseya-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/kaseya/packages/kaseya-packages.yml
  title: ''
  type: Packages
  url: packages/kaseya-packages.yml
- group: build
  href: https://artifacts.apis.io/kaseya/packages/kaseya-packages.yml
  title: ''
  type: SDKs
  url: packages/kaseya-packages.yml
- group: agent
  href: https://artifacts.apis.io/kaseya/well-known/kaseya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaseya-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kaseya/llms/kaseya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaseya-llms.txt
- group: agent
  href: https://artifacts.apis.io/kaseya/mcp/kaseya-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kaseya-mcp.yml
- group: build
  href: https://artifacts.apis.io/kaseya/mcp/kaseya-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kaseya-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/kaseya/conformance/kaseya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaseya-conformance.yml
- group: design
  href: https://artifacts.apis.io/kaseya/errors/kaseya-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaseya-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kaseya/lifecycle/kaseya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kaseya-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kaseya/conventions/kaseya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaseya-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kaseya/changelog/kaseya-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kaseya-changelog.yml
- group: design
  href: https://artifacts.apis.io/kaseya/data-model/kaseya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kaseya-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kaseya/rate-limits/kaseya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kaseya-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kaseya/asyncapi/kaseya-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kaseya-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kaseya/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/kaseya/terms/kaseya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kaseya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kaseya/privacy/kaseya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaseya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kaseya/compliance/kaseya-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kaseya-compliance.yml
- group: other
  href: https://artifacts.apis.io/kaseya/eligibility/kaseya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kaseya-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kaseya/data-license/kaseya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kaseya-data-license.yml
created: '2026-08-01'
description: 'Kaseya is a Miami-based provider of IT and security management software for managed service providers (MSPs) and internal IT teams, delivering its portfolio through the Kaseya 365 and IT Complete platforms. The company owns a large family of separately-branded products, several of which ship public REST APIs: Kaseya BMS (business management / PSA), Datto Autotask PSA, Datto RMM (remote monitoring and management), Kaseya VSA 9 and VSA 10 (endpoint management), IT Glue (IT documentation), myITprocess, Datto BCDR, SaaS Alerts, RocketCyber, Graphus, Spanning and Vonahi vPenTest. Kaseya publishes machine-readable contracts for three of these surfaces — the BMS API 2.0 (OpenAPI 3.0.1), the Datto|Autotask PSA REST API (Swagger 2.0, 3,000+ operations) and the Datto RMM API v2 (OpenAPI 3.1.0) — with the remainder documented in HTML help systems or behind tenant authentication.'
finops:
- has_sources: true
  method: derived
  name: Kaseya Finops
  primary_unit: ''
  service_category: ''
  slug: kaseya-finops
  template: true
image: https://www.kaseya.com/wp-content/uploads/2023/04/kaseya-logo.svg
layout: provider
modified: '2026-08-01'
name: Kaseya
nav: Providers
network: true
overview: 'Kaseya publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 488 APIs, including Account Invoice Settings API, Accounts API, Action Types API, and 485 more. Tagged areas include Company, IT Management, Managed Service Providers, RMM, and Professional Services Automation.


  The Kaseya catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kaseya''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, legal docs, and 40 more developer resources.'
plans:
- name: Kaseya Plans Pricing
  plan_count: 1
  slug: kaseya-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Kaseya Rate Limits
  slug: kaseya-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Kaseya API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 10
  slug: kaseya-rules
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.87
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 56.8
    developer_ergonomics: 62.2
    discoverability: 78.6
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 65.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 77.1
      total: 484
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kaseya/kaseya-2026-08-07T171103.png
security:
- kind: authentication
  name: Kaseya Authentication
  slug: kaseya-authentication
  summary_line: http/apiKey/oauth2 · 6 schemes
- kind: domain-security
  name: Kaseya Domain Security
  slug: kaseya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kaseya Vulnerability Disclosure
  slug: kaseya-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Kaseya Trust Center
  slug: kaseya-trust-center
  summary_line: SOC 2 Type II, CMMC (Cybersecurity Maturity Model Certification)
skill_count: 3
skills:
- name: Query and update Datto Autotask PSA tickets
  slug: kaseya-autotask-query-and-update-tickets
  url: https://artifacts.apis.io/kaseya/skills/kaseya-autotask-query-and-update-tickets.md
- name: Triage and resolve a Kaseya BMS service desk ticket
  slug: kaseya-bms-triage-and-resolve-ticket
  url: https://artifacts.apis.io/kaseya/skills/kaseya-bms-triage-and-resolve-ticket.md
- name: Take a Datto RMM alert from open to remediated
  slug: kaseya-datto-rmm-alert-to-remediation
  url: https://artifacts.apis.io/kaseya/skills/kaseya-datto-rmm-alert-to-remediation.md
slug: kaseya
tags:
- Company
- IT Management
- Managed Service Providers
- RMM
- Professional Services Automation
- Cybersecurity
- Backup and Disaster Recovery
- IT Documentation
- Endpoint Management
- Service Desk
- Ticketing
- Compliance
website: https://www.kaseya.com/
---
