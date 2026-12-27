---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 49.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 414
  human_in_the_loop: 11
  name: Charthop Agentic Access
  operation_count: 738
  slug: charthop-agentic-access
  summary_line: 738 operations · 414 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The access API from Charthop — 2 operation(s) for access.
  name: Charthop Access API
  phrasing_intents:
  - id: getEntityAccess
    intent: Check what I can do with an entity
    question: Can I edit or delete a person or job in my org?
  - id: getUiAccess
    intent: Check what UI actions I can perform
    question: Which UI actions am I allowed to perform in my org?
  phrasing_ops: 2
  slug: charthop-access-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The action API from Charthop — 4 operation(s) for action.
  name: Charthop Action API
  phrasing_intents:
  - id: findActions
    intent: List actions in an organization
    question: Which actions are set up in my organization?
  - id: createAction
    intent: Create an action
    question: How do I create a new action in ChartHop?
  - id: bulkDelete
    intent: Delete several actions at once
    question: Can I delete multiple actions in one request?
  - id: getAction
    intent: Get an action
    question: What steps and status does a particular action have?
  - id: updateAction
    intent: Update an action
    question: Can I change an action's steps after it's created?
  - id: deleteAction
    intent: Delete an action
    question: How do I delete a single action?
  - id: runAction
    intent: Run an action for testing
    question: How do I test an action by running it?
  phrasing_ops: 7
  slug: charthop-action-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The ai API from Charthop — 17 operation(s) for ai.
  name: Charthop AI API
  phrasing_intents:
  - id: listMemories
    intent: List an agent's memories
    question: What memories has an AI agent stored?
  - id: createMemory
    intent: Add a memory for an AI agent
    question: How do I save a fact so an AI agent remembers it?
  - id: getMemory
    intent: Get one AI agent memory
    question: What does a specific agent memory say?
  - id: updateMemory
    intent: Edit an AI agent memory item
    question: How do I change the importance or content of a memory an AI agent holds?
  - id: deleteMemory
    intent: Delete an AI agent memory
    question: How do I delete a memory an agent stored?
  - id: startChat
    intent: Start an AI chat with a question
    question: How do I start a new AI chat with a question?
  - id: findChats
    intent: List an agent's AI chats
    question: Which AI chats has an agent had?
  - id: getSuggestedPrompts
    intent: Get suggested prompts for an AI chat
    question: What suggested prompts can I use to start an AI chat?
  phrasing_ops: 24
  slug: charthop-ai-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The ai-credit-limit API from Charthop — 4 operation(s) for ai-credit-limit.
  name: Charthop AI Credit Limit API
  phrasing_intents:
  - id: findLimits
    intent: List AI credit limits
    question: What AI credit limits are set for my customers?
  - id: createLimit
    intent: Set an AI credit limit
    question: How do I give a customer a monthly AI credit limit?
  - id: getLimitByCustomerMonth
    intent: Get a customer's AI credit limit for a month
    question: What AI credit limit does a customer have for a given month?
  - id: exportReport
    intent: Export the AI credit usage report
    question: Can I export the AI credit usage report as CSV?
  - id: getLimit
    intent: Get an AI credit limit
    question: What is the AI credit limit for a given id?
  - id: updateLimit
    intent: Change an AI credit limit
    question: Can I raise the overage rate on an existing AI credit limit?
  - id: deleteLimit
    intent: Delete an AI credit limit
    question: How do I delete an AI credit limit?
  phrasing_ops: 7
  slug: charthop-ai-credit-limit-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The ai-hint API from Charthop — 3 operation(s) for ai-hint.
  name: Charthop AI Hint API
  phrasing_intents:
  - id: findHints
    intent: List AI hints
    question: Which AI hints are available for my tools?
  - id: createHint
    intent: Create an AI hint
    question: How do I add a new hint that the AI shows when a user types certain keywords?
  - id: generateHint
    intent: Generate placeholder hint content
    question: Can I get a suggested placeholder for a new hint before I write it?
  - id: getHint
    intent: Get an AI hint
    question: What keywords and content does a specific hint contain?
  - id: updateHint
    intent: Update an AI hint
    question: Can I change the keywords or content of an existing hint?
  - id: deleteHint
    intent: Delete an AI hint
    question: How do I remove a hint I no longer want?
  phrasing_ops: 6
  slug: charthop-ai-hint-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The ai-prompt API from Charthop — 4 operation(s) for ai-prompt.
  name: Charthop AI Prompt API
  phrasing_intents:
  - id: findPrompts
    intent: Find AI prompts
    question: How do I find prompts available to me?
  - id: createPrompt
    intent: Create an AI prompt
    question: How do I create a reusable prompt for AI agents?
  - id: testPrompt
    intent: Test an AI prompt
    question: Can I preview how a prompt responds before saving it?
  - id: listPromptTypes
    intent: List prompt types
    question: What prompt types can I create?
  - id: getPrompt
    intent: Get an AI prompt
    question: What system and user prompts make up a given prompt?
  - id: updatePrompt
    intent: Update an AI prompt
    question: Can I change the user prompt of an existing prompt?
  - id: deletePrompt
    intent: Delete an AI prompt
    question: How do I delete an AI prompt I no longer use?
  phrasing_ops: 7
  slug: charthop-ai-prompt-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The app API from Charthop — 18 operation(s) for app.
  name: Charthop App API
  phrasing_intents:
  - id: findGlobalApps
    intent: List global apps
    question: Which global apps are available to install across all organizations?
  - id: createApp
    intent: Create a new app
    question: How do I register a new app with ChartHop?
  - id: getActiveAppInstalls
    intent: List active installs of an app
    question: Which organizations currently have this app installed?
  - id: getAppByName
    intent: Look up an app by name
    question: How do I find an app when I only know its name?
  - id: sendNotification
    intent: Send an email notification from an app
    question: How does an app notify its users by email?
  - id: findApps
    intent: List apps available to an organization
    question: Which apps can I install in my organization?
  - id: findInstalledApps
    intent: List installed apps in an organization
    question: Which apps are installed in my organization?
  - id: installApp
    intent: Install an app for an organization
    question: How do I install an app for my organization?
  phrasing_ops: 26
  slug: charthop-app-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The approval API from Charthop — 12 operation(s) for approval.
  name: Charthop Approval API
  phrasing_intents:
  - id: getApprovalChains
    intent: List approval chains
    question: What approval chains exist for a given entity type?
  - id: createApprovalChain
    intent: Create an approval chain
    question: How do I create an approval chain for a scenario?
  - id: getApprovalChainById
    intent: Get an approval chain
    question: What stages and settings does one approval chain have?
  - id: updateApprovalChain
    intent: Update an approval chain
    question: Can I change the fallback approver on an approval chain?
  - id: deleteApprovalChain
    intent: Delete an approval chain
    question: How do I delete an approval chain?
  - id: duplicateApprovalChain
    intent: Duplicate an approval chain
    question: Can I copy an approval chain with all its stages?
  - id: exportApprovalChain
    intent: Export an approval chain's stages to CSV
    question: Can I export an approval chain's stages as CSV?
  - id: getApprovalRequests
    intent: List approval requests for a chain
    question: Which approval requests exist for an approval chain?
  phrasing_ops: 21
  slug: charthop-approval-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The approval-delegate API from Charthop — 5 operation(s) for approval-delegate.
  name: Charthop Approval Delegate API
  phrasing_intents:
  - id: listDelegates
    intent: List who I am an approval delegate for
    question: Which approval types am I currently a delegate for?
  - id: listAllDelegates
    intent: List every approver's delegates
    question: Who are all the delegates across the organization?
  - id: bulkSetDelegates
    intent: Set or remove several approval delegates at once
    question: Can I change many approval delegates in one batch?
  - id: listDelegatedToMe
    intent: List who has delegated to me
    question: Which approvers have made me their delegate?
  - id: setDelegate
    intent: Set my delegate for an approval type
    question: How do I become the delegate for a given approval type?
  - id: deleteDelegate
    intent: Remove my delegate for an approval type
    question: How do I stop being the delegate for an approval type?
  phrasing_ops: 6
  slug: charthop-approval-delegate-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The approval-request API from Charthop — 4 operation(s) for approval-request.
  name: Charthop Approval Request API
  phrasing_intents:
  - id: findApprovalRequestResponsesByScenario
    intent: List approval request responses for an org
    question: Which approval requests have been responded to across my org?
  - id: getApprovalRequestTimeoffResponseByTimeoffId
    intent: Get an approval request for a time-off entity
    question: How do I see the approval request for a specific time-off request?
  - id: getApprovalRequestScenarioResponseByJobId
    intent: Get an approval request scenario response for a job
    question: How do I see the approval request for a job in a scenario?
  - id: getApprovalRequestScenarioResponseById
    intent: Get an approval request scenario response by id
    question: Can I fetch an approval request scenario response by its id?
  phrasing_ops: 4
  slug: charthop-approval-request-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The assessment API from Charthop — 13 operation(s) for assessment.
  name: Charthop Assessment API
  phrasing_intents:
  - id: findAssessments
    intent: List an organization's assessments
    question: What assessments exist in my organization?
  - id: createAssessment
    intent: Create an assessment
    question: How do I create a new assessment?
  - id: bulkDeleteAssessments
    intent: Delete several assessments at once
    question: Can I delete multiple assessments in one request?
  - id: bulkDuplicateAssessments
    intent: Duplicate several assessments at once
    question: Can I duplicate several assessments in one request?
  - id: bulkChangeAssessmentTypes
    intent: Change the type of several assessments
    question: Can I change the type of many assessments at once?
  - id: getAssessment
    intent: Get one assessment
    question: What are the details of a single assessment?
  - id: updateAssessment
    intent: Update an assessment
    question: How do I change an assessment's label or status?
  - id: deleteAssessment
    intent: Delete one assessment
    question: How do I delete a single assessment?
  phrasing_ops: 16
  slug: charthop-assessment-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The band API from Charthop — 6 operation(s) for band.
  name: Charthop Band API
  phrasing_intents:
  - id: findCompBands
    intent: List comp bands in an organization
    question: What base pay bands exist for a given job level?
  - id: createCompBand
    intent: Create a comp band
    question: How do I add a new base pay band for a job level?
  - id: deleteAllCompBands
    intent: Delete all comp bands on a date
    question: Can I wipe every comp band in an organization on a specific date?
  - id: bulkUpdate
    intent: Apply bulk changes to comp bands
    question: How do I edit several comp bands at once?
  - id: countCompBands
    intent: Count comp bands in an organization
    question: How many comp bands exist in my organization?
  - id: resetCompBands
    intent: Delete all comp band data on a date
    question: Can I clear all comp band data for a date?
  - id: getCompBandSchema
    intent: Get the comp band schema
    question: What fields and job tier configurations does the comp band schema have?
  - id: getCompBandById
    intent: Get a comp band
    question: What base pay range does a specific comp band have?
  phrasing_ops: 10
  slug: charthop-band-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The billing API from Charthop — 3 operation(s) for billing.
  name: Charthop Billing API
  phrasing_intents:
  - id: getBilling
    intent: Get a customer's billing information
    question: What is the billing status of a customer?
  - id: cancelSubscription
    intent: Cancel a customer's subscription
    question: How do I cancel a customer's subscription?
  - id: checkout
    intent: Check out a customer to pay for their subscription
    question: How do I bill a customer for their subscription?
  phrasing_ops: 3
  slug: charthop-billing-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The budget API from Charthop — 3 operation(s) for budget.
  name: Charthop Budget API
  phrasing_intents:
  - id: findBudgets
    intent: List budgets in an organization
    question: Which budgets exist in my organization?
  - id: createBudget
    intent: Create a budget
    question: How do I create a budget for a department?
  - id: calculateBudgetUsage
    intent: Estimate budget usage
    question: How much of a budget would be used if I set it up this way?
  - id: getBudget
    intent: Get a budget
    question: What are the details of a specific budget?
  - id: updateBudget
    intent: Update a budget
    question: How do I change a budget's amount or owner?
  - id: deleteBudget
    intent: Delete a budget
    question: How do I delete a budget?
  phrasing_ops: 6
  slug: charthop-budget-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The budget-pool API from Charthop — 4 operation(s) for budget-pool.
  name: Charthop Budget Pool API
  phrasing_intents:
  - id: findBudgetPools
    intent: List budget pools for an org
    question: Which budget pools exist in my org?
  - id: createBudgetPool
    intent: Create a budget pool
    question: How do I create a budget pool for a comp review?
  - id: findBudgetPool
    intent: Get a budget pool
    question: What are the settings of one budget pool?
  - id: updateBudgetPool
    intent: Update a budget pool
    question: Can I change the visibility of an existing budget pool?
  - id: deleteBudgetPool
    intent: Delete a budget pool
    question: How do I delete a budget pool?
  - id: getGuidelinesForBudgetPool
    intent: Get a budget pool's guidelines
    question: What guidelines apply to a budget pool?
  - id: previewBudget
    intent: Preview a budget pool's allocation
    question: How much would each job get under a budget pool?
  phrasing_ops: 7
  slug: charthop-budget-pool-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The calendar API from Charthop — 10 operation(s) for calendar.
  name: Charthop Calendar API
  phrasing_intents:
  - id: findCalendarEntries
    intent: List calendar entries for a date range
    question: How do I pull the team's birthdays and anniversaries for a month?
  - id: getCalendars
    intent: List calendars visible to me
    question: Which calendars can I see in my organization?
  - id: createCalendar
    intent: Create a new calendar
    question: How do I create a new calendar for a team or event type?
  - id: getV2OrgByOrgIdCalendarEvent
    intent: List calendar events with exclusive end dates
    question: How do I get calendar events that end on a specific day, not including that day?
  - id: createCalendarEntry
    intent: Add an event to a calendar
    question: How do I add a birthday or team event to a calendar?
  - id: findCalendarEntriesCondensed
    intent: List calendar events with condensed entries
    question: How do I see calendar events when there are too many of the same entry?
  - id: getCalendarEntriesAsIcalendar
    intent: Export calendar events as iCalendar
    question: How do I export my team's calendar events into an iCalendar file?
  - id: importCsv
    intent: Import calendar events from a CSV
    question: How do I bulk import calendar events from a spreadsheet?
  phrasing_ops: 16
  slug: charthop-calendar-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The category API from Charthop — 2 operation(s) for category.
  name: Charthop Category API
  phrasing_intents:
  - id: getCategories
    intent: List an organization's categories
    question: What categories are available in my ChartHop organization?
  - id: createCategory
    intent: Create a category
    question: How do I create a new category for my organization?
  - id: getCategory
    intent: Get an organization category
    question: What fields are in a particular category?
  - id: updateCategory
    intent: Update an organization category
    question: How do I rename an existing category?
  - id: deleteCategory
    intent: Delete a category
    question: How do I delete a category?
  phrasing_ops: 5
  slug: charthop-category-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The category-sort API from Charthop — 2 operation(s) for category-sort.
  name: Charthop Category Sort API
  phrasing_intents:
  - id: getCategorySort
    intent: Get the category sort order
    question: What order are my categories sorted in?
  - id: createCategorySort
    intent: Create a category sort
    question: Can I create a category sort only if it doesn't already exist?
  - id: updateOrCreateCategorySort
    intent: Create or update category sort
    question: How do I set the category sort order for an org?
  - id: updateCategorySort
    intent: Update an existing category sort
    question: Can I change the order of categories that already have a sort?
  - id: deleteCategorySort
    intent: Delete a category sort
    question: How do I remove the category sort order?
  - id: upsertCategorySort
    intent: Create or update category sort (upsert)
    question: Is there an upsert call that creates or updates category sort?
  phrasing_ops: 6
  slug: charthop-category-sort-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The change API from Charthop — 14 operation(s) for change.
  name: Charthop Change API
  phrasing_intents:
  - id: findChanges
    intent: List recent changes across an org
    question: What changes have happened across my organization recently?
  - id: bulkChange
    intent: Apply a series of changes at once
    question: How do I apply many changes to an org in a single request?
  - id: bulkUpdate
    intent: Bulk update a set of jobs
    question: How do I change the same field on many jobs at once?
  - id: findCompensationHistory
    intent: List compensation history for an org
    question: What has been the history of pay changes for my organization?
  - id: departRehire
    intent: Create a depart and rehire pair
    question: How do I record someone leaving and coming back in the same change?
  - id: findScenarioChanges
    intent: List changes for one scenario
    question: What changes are in a particular scenario?
  - id: syncChange
    intent: Create a change only if it doesn't exist
    question: How do I create a change without duplicating one that already exists?
  - id: getChange
    intent: Get a change by id
    question: What exactly happened in a specific change?
  phrasing_ops: 16
  slug: charthop-change-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The comment API from Charthop — 5 operation(s) for comment.
  name: Charthop Comment API
  phrasing_intents:
  - id: createComment
    intent: Post a comment on an entity
    question: How do I leave a comment on a person or job in ChartHop?
  - id: findCompReviewComments
    intent: List comments on a comp review
    question: What comments have been left on a comp review?
  - id: findComments
    intent: List comments on an entity
    question: How do I see all comments on a person or job?
  - id: findScenarioComments
    intent: List comments on a scenario
    question: What comments have been left on a scenario?
  - id: getComment
    intent: Get a comment
    question: How do I read one comment?
  - id: updateComment
    intent: Edit a comment
    question: How do I edit a comment I already posted?
  - id: deleteComment
    intent: Delete a comment
    question: How do I delete a comment?
  phrasing_ops: 7
  slug: charthop-comment-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The comp-review API from Charthop — 25 operation(s) for comp-review.
  name: Charthop Comp Review API
  phrasing_intents:
  - id: findCompReviews
    intent: List compensation reviews in an org
    question: Which compensation reviews exist in my organization?
  - id: createCompReview
    intent: Create a compensation review
    question: How do I start a new comp review for a set of employees?
  - id: bulkDelete
    intent: Delete several comp reviews at once
    question: Can I remove a batch of comp reviews in one call?
  - id: bulkDuplicate
    intent: Duplicate several comp reviews at once
    question: Can I copy a whole batch of comp reviews in one request?
  - id: getCompReviewById
    intent: Get one compensation review
    question: What are the details of a specific comp review?
  - id: updateCompReview
    intent: Update a compensation review
    question: Can I change the label or status of an existing comp review?
  - id: deleteCompReview
    intent: Delete a compensation review
    question: How do I delete one comp review?
  - id: getApprovalRequestsForCompReview
    intent: List approval requests for a comp review
    question: Which approvers have been asked to review a comp review?
  phrasing_ops: 28
  slug: charthop-comp-review-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The content API from Charthop — 6 operation(s) for content.
  name: Charthop Content API
  phrasing_intents:
  - id: findContent
    intent: List content pages in an organization
    question: What content pages exist in my ChartHop organization?
  - id: createContent
    intent: Create a content page
    question: How do I create a new content page with blocks and a cover image?
  - id: updateHomepage
    intent: Update the organization homepage
    question: How do I change the homepage content of my organization?
  - id: renderHomepage
    intent: Render the homepage content
    question: What does the organization homepage look like when rendered?
  - id: getContentByPath
    intent: Get a content page by path
    question: How do I fetch a content page when I know its path?
  - id: renderContentByPath
    intent: Render a content page by path
    question: How do I render a content page's blocks so I can see it as a reader?
  - id: getContent
    intent: Get a piece of content
    question: Can I fetch a specific item of content in ChartHop by its id?
  - id: updateContent
    intent: Update a content page
    question: How do I change the title or blocks of an existing content page?
  phrasing_ops: 9
  slug: charthop-content-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The customer API from Charthop — 4 operation(s) for customer.
  name: Charthop Customer API
  phrasing_intents:
  - id: findCustomers
    intent: List customers
    question: Which customers are on a trial as of today?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer with a trial?
  - id: getCustomer
    intent: Get a customer
    question: What products and ARR does a customer have?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's billing address?
  - id: getCustomerInvoices
    intent: List a customer's invoices
    question: What invoices have been issued to a customer?
  - id: getCharthopSubscription
    intent: Get a customer's subscription
    question: What subscription does a customer have?
  - id: updateSubscription
    intent: Change a customer's subscription payment method
    question: How do I switch a customer's subscription to paid by invoice?
  phrasing_ops: 7
  slug: charthop-customer-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The data-view API from Charthop — 2 operation(s) for data-view.
  name: Charthop Data View API
  phrasing_intents:
  - id: findDataViews
    intent: List data views in an organization
    question: Which data views exist in my organization?
  - id: createDataView
    intent: Create a data view
    question: How do I create a data view to show a filtered list of people?
  - id: getDataView
    intent: Get a data view
    question: How do I see the columns and filter of one data view?
  - id: updateDataView
    intent: Update a data view
    question: How do I change the filter on an existing data view?
  - id: deleteDataView
    intent: Delete a data view
    question: How do I delete a data view I no longer use?
  phrasing_ops: 5
  slug: charthop-data-view-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The email-template API from Charthop — 5 operation(s) for email-template.
  name: Charthop Email Template API
  phrasing_intents:
  - id: createEmailTemplate
    intent: Create an email template
    question: How do I create a new email template for onboarding or notifications?
  - id: getEssentialEmailTemplates
    intent: List essential email templates
    question: Which email templates are essential and can't be deleted?
  - id: getEmailTemplateByName
    intent: Get an email template by name
    question: How do I look up an email template by its name?
  - id: getNonEssentialEmailTemplates
    intent: List non-essential email templates
    question: What custom email templates have I created?
  - id: updateEmailTemplate
    intent: Update an email template
    question: How do I change the category of an existing email template?
  phrasing_ops: 5
  slug: charthop-email-template-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The event API from Charthop — 5 operation(s) for event.
  name: Charthop Event API
  phrasing_intents:
  - id: findEvents
    intent: List past events in an org
    question: What events happened in my org last month?
  - id: createAppInboundEvent
    intent: Send an inbound event to an app
    question: How do I send an inbound event from my app to ChartHop?
  - id: createAppOutboundEvent
    intent: Send an outbound event from an app
    question: How do I send an outbound event from my app to ChartHop?
  - id: getEvent
    intent: Get an event with its payload
    question: What exactly happened in a particular event, including its payload?
  - id: replayEvent
    intent: Resend notifications for an event
    question: How do I resend the notifications for an event I already sent?
  phrasing_ops: 5
  slug: charthop-event-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The exchange-rate API from Charthop — 5 operation(s) for exchange-rate.
  name: Charthop Exchange Rate API
  phrasing_intents:
  - id: getExchangeRates
    intent: Get the exchange rate for a date
    question: What was the exchange rate on a given date?
  - id: setExchangeRates
    intent: Set USD-based exchange rates for a date
    question: How do I set the USD-based exchange rates for a date?
  - id: deleteExchangeRate
    intent: Delete a custom exchange rate
    question: How do I remove a custom exchange rate for a currency on a date?
  - id: getCustomExchangeRates
    intent: Get the org's custom exchange rates
    question: What custom exchange rates has my org set?
  - id: bulkUpdateCustomExchangeRates
    intent: Bulk update custom exchange rates
    question: How do I bulk update custom exchange rates for a date?
  - id: getGlobalExchangeRates
    intent: Get the global USD exchange rates
    question: What are the global USD exchange rates for a date?
  - id: getCurrencyRateHistory
    intent: See custom exchange rates for a date range
    question: How do I see my organization's custom exchange rates for a period?
  phrasing_ops: 7
  slug: charthop-exchange-rate-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The export API from Charthop — 13 operation(s) for export.
  name: Charthop Export API
  phrasing_intents:
  - id: exportCsvChanges
    intent: Export a roster change log as CSV
    question: How do I export the roster change log as a CSV file?
  - id: exportCsvCompensationHistory
    intent: Export compensation history as CSV
    question: Can I export each compensation change as a row in a CSV?
  - id: exportCsvFields
    intent: Export custom fields as CSV
    question: How do I export custom fields to a CSV file?
  - id: exportCsvScenario
    intent: Export a scenario's change log as CSV
    question: Can I export a scenario's change log as a CSV?
  - id: exportCsvScenarioComments
    intent: Export a scenario's comments as CSV
    question: How do I export the comments on a scenario as a CSV?
  - id: exportCsvScenarios
    intent: Export the scenario list as CSV
    question: Can I export the org's scenario list as a CSV?
  - id: exportCsvSnapshot
    intent: Export the current roster as CSV
    question: How do I export the current roster as a CSV file?
  - id: exportToCsvTasks
    intent: Export review tasks as CSV
    question: Can I export the tasks for a review as a CSV?
  phrasing_ops: 13
  slug: charthop-export-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The expression API from Charthop — 2 operation(s) for expression.
  name: Charthop Expression API
  phrasing_intents:
  - id: evaluateExpression
    intent: Evaluate a carrot expression
    question: How do I run a carrot expression against a specific entity?
  - id: validateExpressions
    intent: Validate carrot expressions
    question: Can I check several carrot expressions for syntax errors before using them?
  phrasing_ops: 2
  slug: charthop-expression-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The field API from Charthop — 10 operation(s) for field.
  name: Charthop Field API
  phrasing_intents:
  - id: findFields
    intent: List custom fields in an organization
    question: What custom fields exist in my ChartHop organization?
  - id: createField
    intent: Create a custom field
    question: How do I add a new custom field to a table?
  - id: getBuiltinFields
    intent: List an organization's built-in fields
    question: What built-in fields does our organization already have?
  - id: getUncategorizedFields
    intent: List uncategorized fields
    question: Which fields don't belong to any category?
  - id: getFieldsInCategory
    intent: List fields in a category
    question: What fields are in a particular category?
  - id: deleteFields
    intent: Delete custom fields
    question: How do I remove fields I no longer use?
  - id: removeFieldCategory
    intent: Remove fields from all categories
    question: How do I take fields out of every category they're in?
  - id: removeFieldOverrides
    intent: Remove field overrides
    question: How do I clear overrides on several fields?
  phrasing_ops: 13
  slug: charthop-field-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The file API from Charthop — 6 operation(s) for file.
  name: Charthop File API
  phrasing_intents:
  - id: findFiles
    intent: List files in an organization
    question: Which files have been uploaded to my organization?
  - id: uploadFile
    intent: Upload a file to an organization
    question: How do I upload a file to ChartHop for an employee?
  - id: queryFiles
    intent: Query file data with person field values
    question: Can I get file data along with the people fields it references?
  - id: exportFiles
    intent: Export files as a zip
    question: Can I download all files uploaded between two dates as a zip?
  - id: exportFilesCsv
    intent: Export file metadata as CSV
    question: Can I get a CSV of file metadata for a date range?
  - id: getFileMetadata
    intent: Get a file's metadata
    question: What metadata is stored for a file?
  - id: updateFile
    intent: Update a file's metadata
    question: Can I change the sensitivity level of an existing file?
  - id: deleteFile
    intent: Delete a file
    question: How do I delete a file from an organization?
  phrasing_ops: 9
  slug: charthop-file-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The form API from Charthop — 15 operation(s) for form.
  name: Charthop Form API
  phrasing_intents:
  - id: findForms
    intent: List forms in an organization
    question: What forms exist in my organization?
  - id: createForm
    intent: Create a form
    question: How do I create a new form for employees to fill out?
  - id: getAvailableForms
    intent: List forms applicable to an entity
    question: Which forms apply to a given person or job?
  - id: deleteForms
    intent: Delete forms in bulk
    question: Can I delete several forms at once?
  - id: findFormsForPerson
    intent: List forms a person can fill out
    question: What forms are open to a particular employee?
  - id: updateFormStatus
    intent: Activate or deactivate forms
    question: How do I activate a form that is inactive?
  - id: getForm
    intent: Get a form by id
    question: What blocks and settings does a specific form have?
  - id: updateForm
    intent: Update an existing form
    question: Can I change the blocks or approval settings of an existing form?
  phrasing_ops: 19
  slug: charthop-form-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The form-response API from Charthop — 11 operation(s) for form-response.
  name: Charthop Form Response API
  phrasing_intents:
  - id: findFormResponses
    intent: List form responses
    question: Which people submitted a given form in my org?
  - id: getFormResponseCount
    intent: Count form responses
    question: How many responses have been submitted to a form?
  - id: exportFormResponses
    intent: Export form responses
    question: Can I export all responses to a form as a CSV?
  - id: importCsv
    intent: Import form responses from CSV
    question: How do I bulk import responses from a CSV file?
  - id: downloadImportCsvTemplate
    intent: Download a form import CSV template
    question: Where do I get a CSV template for importing form responses?
  - id: getFormResponse
    intent: Get a form response
    question: What answers did a person give on a submitted form?
  - id: updateFormResponse
    intent: Update a form response's metadata
    question: Can I change who has access to a form response?
  - id: updateFormResponseAnswers
    intent: Update a form response's answers
    question: Can I change the answers on a submitted form without resubmitting it?
  phrasing_ops: 14
  slug: charthop-form-response-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The goal API from Charthop — 5 operation(s) for goal.
  name: Charthop Goal API
  phrasing_intents:
  - id: findGoals
    intent: Find goals
    question: Which goals does a person own or support in my org?
  - id: createGoal
    intent: Create a goal
    question: How do I create a new goal with owners and a date range?
  - id: exportGoals
    intent: Export goals to CSV
    question: Can I export all goals in my org as CSV?
  - id: getGoal
    intent: Get a goal
    question: What are the details of one goal?
  - id: updateGoal
    intent: Update a goal
    question: Can I change the owners or dates of an existing goal?
  - id: deleteGoal
    intent: Delete a goal
    question: How do I delete a goal?
  - id: copyGoal
    intent: Copy a goal and its targets
    question: Can I copy a goal into a new goal with its targets?
  - id: findGoalsGraph
    intent: Find parent and child goals
    question: Which goals are above and below a given goal?
  phrasing_ops: 8
  slug: charthop-goal-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The goal-type API from Charthop — 2 operation(s) for goal-type.
  name: Charthop Goal Type API
  phrasing_intents:
  - id: findGoalTypes
    intent: List goal types
    question: What goal types exist for tracking objectives?
  - id: createGoalType
    intent: Create a goal type
    question: How do I add a new goal type for tracking objectives?
  - id: getGoalType
    intent: Get a goal type
    question: What are the settings of one goal type?
  - id: updateGoalType
    intent: Update a goal type
    question: Can I rename an existing goal type?
  - id: deleteGoalType
    intent: Delete a goal type
    question: How do I remove a goal type?
  phrasing_ops: 5
  slug: charthop-goal-type-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The goalProgress API from Charthop — 2 operation(s) for goalprogress.
  name: Charthop Goal Progress API
  phrasing_intents:
  - id: findGoalProgress
    intent: List progress updates for a goal
    question: How do I see progress updates on a goal?
  - id: createGoalProgress
    intent: Record a goal progress update
    question: How do I record progress on a goal?
  - id: getGoalProgress
    intent: Get a goal progress update
    question: How do I read one goal progress update?
  - id: updateGoalProgress
    intent: Update a goal progress update
    question: How do I change a goal progress update?
  - id: deleteGoalProgress
    intent: Delete a goal progress update
    question: How do I delete a goal progress update?
  phrasing_ops: 5
  slug: charthop-goalprogress-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The goalTarget API from Charthop — 3 operation(s) for goaltarget.
  name: Charthop Goal Target API
  phrasing_intents:
  - id: findGoalTargets
    intent: List the targets of a goal
    question: What targets are set on a goal?
  - id: createGoalTarget
    intent: Add a target to a goal
    question: How do I set a target value on a goal?
  - id: getGoalTarget
    intent: Get a goal target
    question: What is the target value set on a goal?
  - id: updateGoalTarget
    intent: Update a goal target
    question: Can I change the target values on a goal?
  - id: deleteGoalTarget
    intent: Delete a goal target
    question: How do I remove a target I no longer need from a goal?
  - id: getGoalTargetActual
    intent: Get a goal target's current actual value
    question: What is the actual value of a goal target right now?
  phrasing_ops: 6
  slug: charthop-goaltarget-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The group API from Charthop — 17 operation(s) for group.
  name: Charthop Group API
  phrasing_intents:
  - id: findGroups
    intent: Find groups of a certain type
    question: How do I find all teams or departments of a given type in an org?
  - id: deleteGroups
    intent: Mark several groups as deleted
    question: How do I delete a batch of groups at once?
  - id: countGroups
    intent: Count groups in an org
    question: How many groups exist in my organization?
  - id: findGroupGraph
    intent: Get the group hierarchy
    question: How do I see the reporting hierarchy of a group?
  - id: importCsv
    intent: Import groups from a CSV file
    question: How do I bulk import groups from a CSV?
  - id: downloadImportCsvTemplate
    intent: Download a group import CSV template
    question: Where do I get the CSV template for importing groups?
  - id: undeleteGroups
    intent: Restore deleted groups
    question: How do I bring back groups I deleted?
  - id: getGroup
    intent: Get one group
    question: How do I look up a single group by its ID?
  phrasing_ops: 18
  slug: charthop-group-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The group-type API from Charthop — 2 operation(s) for group-type.
  name: Charthop Group Type API
  phrasing_intents:
  - id: findGroupTypes
    intent: List group types in an organization
    question: What group types exist in my organization?
  - id: createGroupType
    intent: Create a group type
    question: How do I create a group type for a specific field?
  - id: getGroupType
    intent: Get a group type
    question: What settings does a particular group type have?
  - id: updateGroupType
    intent: Update a custom group type
    question: How do I require positions in a group type?
  - id: deleteGroupType
    intent: Delete a group type
    question: How do I delete a group type?
  phrasing_ops: 5
  slug: charthop-group-type-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The guideline API from Charthop — 3 operation(s) for guideline.
  name: Charthop Guideline API
  phrasing_intents:
  - id: findGuidelinesForCompReview
    intent: List guidelines for a comp review
    question: What guidelines apply to a particular comp review?
  - id: createGuideline
    intent: Create a comp review guideline
    question: How do I set a guideline that targets a specific field and flags deviations?
  - id: findGuideline
    intent: Get a comp review guideline
    question: What does one guideline target and how is it calculated?
  - id: updateGuideline
    intent: Update a comp review guideline
    question: Can I change the calculation type of an existing guideline?
  - id: deleteGuideline
    intent: Delete a comp review guideline
    question: How do I remove a guideline from a comp review?
  - id: calculateGuideline
    intent: Calculate a guideline's values
    question: What would a guideline's target values be for each employee?
  phrasing_ops: 6
  slug: charthop-guideline-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The import API from Charthop — 6 operation(s) for import.
  name: Charthop Import API
  phrasing_intents:
  - id: importDataCsvWithColumnMatch
    intent: Match CSV columns before importing
    question: How do I map my CSV columns to ChartHop fields before importing?
  - id: importDataCsv
    intent: Import CSV data into an org
    question: How do I bulk import employee and job data from a CSV file?
  - id: importDataCsvWithFilePath
    intent: Import a CSV from a file path
    question: Can I import a CSV by its file path instead of uploading it?
  - id: initialColumnMatch
    intent: Parse a CSV for column matching
    question: How do I parse a CSV file to see what columns it has before importing?
  - id: importTimeOffBalances
    intent: Import time off balance data
    question: How do I import time off balances from a CSV file?
  - id: validateSpreadsheetFormat
    intent: Check a spreadsheet file is importable
    question: Is my spreadsheet file valid for importing?
  phrasing_ops: 6
  slug: charthop-import-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The job API from Charthop — 10 operation(s) for job.
  name: Charthop Job API
  phrasing_intents:
  - id: findJobs
    intent: Find jobs in an organization
    question: How do I find all jobs in an organization?
  - id: createJob
    intent: Create a job
    question: How do I add a new job to an organization?
  - id: bulkUpdate
    intent: Update many jobs at once
    question: How do I change several jobs in one request?
  - id: countJobs
    intent: Count jobs or people in an organization
    question: How many jobs exist in an organization?
  - id: findJobsGraph
    intent: Get jobs from a region of the job graph
    question: How do I get the jobs under a particular job in the org chart?
  - id: findJobsGrouped
    intent: Group jobs by an expression
    question: How do I group jobs by department or location?
  - id: getJobsByPersonIds
    intent: Find jobs for a set of people
    question: Which jobs are held by a given set of people?
  - id: getJobSubcounts
    intent: Count jobs by field value
    question: How many jobs fall into each department or location?
  phrasing_ops: 13
  slug: charthop-job-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The job-code API from Charthop — 8 operation(s) for job-code.
  name: Charthop Job Code API
  phrasing_intents:
  - id: findJobCodes
    intent: List job codes in an organization
    question: What job codes exist in my organization?
  - id: createJobCode
    intent: Create a job code
    question: How do I add a new job code like Director of Engineering?
  - id: exportJobCodes
    intent: Export job codes
    question: Can I export all job codes to a CSV or Excel file?
  - id: importCsv
    intent: Import job codes from a CSV file
    question: How do I bulk import job codes from a spreadsheet?
  - id: downloadImportCsvTemplate
    intent: Download a job code import template
    question: Where do I get the CSV template for importing job codes?
  - id: getJobCodeLinkedFields
    intent: List fields linked to a job code
    question: Which fields are linked to a particular job code?
  - id: matchJobsToJobCodes
    intent: Match jobs to job codes with AI
    question: Can AI suggest job codes for my jobs?
  - id: resetJobCodeMatch
    intent: Reset a job code matching process
    question: How do I reset a completed job code matching process?
  phrasing_ops: 11
  slug: charthop-job-code-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The job-level API from Charthop — 2 operation(s) for job-level.
  name: Charthop Job Level API
  phrasing_intents:
  - id: findJobLevels
    intent: List job levels in an organization
    question: What job levels exist in my organization?
  - id: createJobLevel
    intent: Create a job level
    question: How do I add a new job level to an organization?
  - id: getJobLevelById
    intent: Get a job level
    question: What is the label and code of a specific job level?
  - id: updateJobLevel
    intent: Update a job level
    question: How do I rename an existing job level?
  - id: deleteJobLevel
    intent: Delete a job level
    question: How do I remove a job level from an organization?
  phrasing_ops: 5
  slug: charthop-job-level-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The legalDoc API from Charthop — 2 operation(s) for legaldoc.
  name: Charthop Legal Doc API
  phrasing_intents:
  - id: createLegalDoc
    intent: Create a legal document
    question: How do I create a new legal document for a form?
  - id: getLegalDoc
    intent: Retrieve a legal document
    question: How do I fetch a legal document by name?
  phrasing_ops: 2
  slug: charthop-legaldoc-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The mcp API from Charthop — 2 operation(s) for mcp.
  name: Charthop MCP API
  phrasing_intents:
  - id: handleMessageNoOrg
    intent: Send an MCP message to an agent app
    question: How does an agent app receive a JSON-RPC message over streamable HTTP?
  - id: streamNoOrg
    intent: Open an org-less MCP stream
    question: Can my agent open a server-sent event stream without an org?
  - id: handleMessageForOrg
    intent: Send an MCP message to an agent app in an org
    question: Can an MCP server talk to an agent app inside a specific organization?
  - id: stream
    intent: Open an MCP stream for an org
    question: Can my agent open a server-sent event stream for an org?
  phrasing_ops: 4
  slug: charthop-mcp-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The media API from Charthop — 4 operation(s) for media.
  name: Charthop Media API
  phrasing_intents:
  - id: uploadGlobalMedia
    intent: Upload a global piece of media
    question: How do I upload a company-wide image or logo?
  - id: getGlobalMedia
    intent: Get metadata for a global piece of media
    question: What are the details of a company-wide image?
  - id: uploadMedia
    intent: Upload media for an organization
    question: How do I upload an image for one organization?
  - id: getMedia
    intent: Get metadata for an organization's media
    question: What are the details of an organization's uploaded image?
  phrasing_ops: 4
  slug: charthop-media-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The message API from Charthop — 7 operation(s) for message.
  name: Charthop Message API
  phrasing_intents:
  - id: createMessage
    intent: Send a message to a user
    question: How do I send a notification to a particular user?
  - id: bulkMarkAsRead
    intent: Mark several messages as read
    question: How do I mark a batch of messages as read?
  - id: bulkMarkAsSeen
    intent: Mark several messages as seen
    question: How do I mark a batch of messages as seen?
  - id: me
    intent: List my messages
    question: What notifications have I received?
  - id: getMessageByKey
    intent: Get a message by its key
    question: How do I fetch a message by its key?
  - id: getMessage
    intent: Get a user message by its id
    question: How do I read a message a user has received?
  - id: markAsRead
    intent: Mark a message as read
    question: How do I mark a single message as read?
  phrasing_ops: 7
  slug: charthop-message-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The metric API from Charthop — 1 operation(s) for metric.
  name: Charthop Metric API
  phrasing_intents:
  - id: recordMetric
    intent: Record a daily metric value
    question: How do I record a daily KPI value for a metric?
  phrasing_ops: 1
  slug: charthop-metric-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The multiplier API from Charthop — 2 operation(s) for multiplier.
  name: Charthop Multiplier API
  phrasing_intents:
  - id: findMultipliers
    intent: List comp band multipliers
    question: Which comp band multipliers exist in my organization?
  - id: createMultiplier
    intent: Create a comp band multiplier
    question: How do I add a multiplier that adjusts comp band values?
  - id: getMultiplierById
    intent: Get a comp band multiplier
    question: What value and expression does a specific multiplier have?
  - id: updateMultiplier
    intent: Update a comp band multiplier
    question: Can I change the value of an existing multiplier?
  - id: deleteMultiplier
    intent: Delete a comp band multiplier
    question: How do I remove a comp band multiplier?
  phrasing_ops: 5
  slug: charthop-multiplier-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The notification API from Charthop — 1 operation(s) for notification.
  name: Charthop Notification API
  phrasing_intents:
  - id: sendNotifications
    intent: Send an email or in-app notification
    question: How do I send a notification to a list of users in ChartHop?
  phrasing_ops: 1
  slug: charthop-notification-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The org API from Charthop — 13 operation(s) for org.
  name: Charthop Org API
  phrasing_intents:
  - id: getOrgBySlugNoAuth
    intent: Check whether an org slug is valid
    question: Is a given org slug already taken?
  - id: findOrgs
    intent: Find organizations by name or other criteria
    question: How do I find organizations whose names match a search term?
  - id: createOrg
    intent: Create a new organization
    question: How do I create a new organization with a slug and currencies?
  - id: validateAppInstallAuthorizationCode
    intent: Validate an app install authorization code
    question: Is my app install authorization code valid?
  - id: getOrgBySlug
    intent: Look up an organization by its slug
    question: How do I find an organization when I only know its slug?
  - id: getOrg
    intent: Get an organization by ID
    question: How do I fetch an organization's details using its ID?
  - id: updateOrg
    intent: Update an existing organization
    question: How do I change an organization's currency or timezone?
  - id: getUserAccess
    intent: Check my access to an organization
    question: What access do I currently have to a given organization?
  phrasing_ops: 15
  slug: charthop-org-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The org-config API from Charthop — 1 operation(s) for org-config.
  name: Charthop Org Config API
  phrasing_intents:
  - id: getOrgConfig
    intent: Get an organization's configuration
    question: What are the current settings for my organization's configuration?
  - id: createOrgConfig
    intent: Create an organization config
    question: How do I set up default fields and approval chains for a new organization?
  - id: updateOrgConfig
    intent: Update an organization's configuration
    question: Can I change which fields are required for jobs in an existing org?
  phrasing_ops: 3
  slug: charthop-org-config-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The person API from Charthop — 8 operation(s) for person.
  name: Charthop Person API
  phrasing_intents:
  - id: findPersons
    intent: Find people in the organization
    question: How do I find people in my organization by name?
  - id: createPerson
    intent: Add a person to the organization
    question: How do I add a new employee to my organization?
  - id: countPersons
    intent: Count people in the organization
    question: How many people are in my organization?
  - id: countPersonsWithoutUser
    intent: Count people who can be invited as users
    question: How many people in my organization don't have a user account yet?
  - id: findPersonsGrouped
    intent: Group people by an expression
    question: How do I group people by department or location?
  - id: findPersonsWithoutUser
    intent: Find people to invite as users
    question: Which people in my organization don't have a user account yet?
  - id: getPersonSubcounts
    intent: Count people per value of a field
    question: How many people fall into each department or location?
  - id: getPersonTotals
    intent: Compute totals for people matching a query
    question: What are the total headcount and payroll for people matching a query?
  phrasing_ops: 11
  slug: charthop-person-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The policy API from Charthop — 6 operation(s) for policy.
  name: Charthop Policy API
  phrasing_intents:
  - id: findPolicies
    intent: List org policies
    question: What policies are defined in my organization?
  - id: createPolicy
    intent: Create a policy
    question: How do I define a new policy for my organization?
  - id: getPolicyActions
    intent: List entity:action maps allowed on a policy
    question: Which entity and action combinations does a policy rule allow?
  - id: exportPolicies
    intent: Export policies to CSV
    question: Can I export all policies to a CSV file?
  - id: validatePolicy
    intent: Check a policy definition for validity
    question: Is this policy definition valid before I create it?
  - id: getPolicy
    intent: Get a policy by id
    question: What rules does a specific policy contain?
  - id: updatePolicy
    intent: Update an existing policy
    question: Can I change the rules of a policy I already have?
  - id: deletePolicy
    intent: Delete a policy
    question: How do I delete a policy I no longer need?
  phrasing_ops: 9
  slug: charthop-policy-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The preload API from Charthop — 1 operation(s) for preload.
  name: Charthop Preload API
  phrasing_intents:
  - id: getPreloadData
    intent: Load data the web app needs
    question: What does the ChartHop web app need to load when I open it?
  phrasing_ops: 1
  slug: charthop-preload-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The process API from Charthop — 13 operation(s) for process.
  name: Charthop Process API
  phrasing_intents:
  - id: findProcesses
    intent: List previously run processes
    question: Which processes have run in my org recently?
  - id: createProcess
    intent: Start a new process
    question: How do I kick off a new process for a user?
  - id: getAppProcessStatus
    intent: Check the last sync for an app user
    question: When did an app user last sync successfully?
  - id: createSelfServeProcess
    intent: Start a self-serve process from a file
    question: How do I start a self-serve process from an uploaded spreadsheet?
  - id: createProcessWithUserId
    intent: Create a process with a custom create ID
    question: Can I assign my own create ID to a new process?
  - id: getProcess
    intent: Check a process's status
    question: Is my process done yet?
  - id: updateProcess
    intent: Update a process's status or progress
    question: How do I mark a process as done or update its progress?
  - id: decrement
    intent: Step an async process backward
    question: Can I step an asynchronous process back to the previous step?
  phrasing_ops: 17
  slug: charthop-process-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The product API from Charthop — 3 operation(s) for product.
  name: Charthop Product API
  phrasing_intents:
  - id: findProducts
    intent: List all products
    question: Which products are available in ChartHop?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product with its features and Stripe ID?
  - id: findFeatures
    intent: List all product features
    question: What features can I attach to a product?
  - id: getProduct
    intent: Get a product
    question: How do I look up one product by ID?
  - id: updateProduct
    intent: Update a product
    question: Can I deactivate a product without deleting it?
  phrasing_ops: 5
  slug: charthop-product-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The profile-tab API from Charthop — 7 operation(s) for profile-tab.
  name: Charthop Profile Tab API
  phrasing_intents:
  - id: findProfileTabs
    intent: List profile tabs in an organization
    question: What profile tabs exist in my organization?
  - id: createProfileTab
    intent: Create a profile tab
    question: How do I add a new tab to the profile view?
  - id: findProfileTabsForJob
    intent: List profile tabs applicable to a job
    question: Which profile tabs apply to a given job?
  - id: evaluateProfileTabForJob
    intent: Evaluate a profile tab on a job
    question: What does a particular profile tab show on a job?
  - id: findProfileTabsForPerson
    intent: List profile tabs applicable to a person
    question: Which profile tabs appear on a given person's profile?
  - id: evaluateProfileTabForPerson
    intent: Evaluate a profile tab on a person
    question: What does a particular profile tab show on a person?
  - id: findProfileTabHistory
    intent: Get the history of a profile tab on a person
    question: What has changed on a person's profile tab over time?
  - id: getProfileTab
    intent: Get a profile tab
    question: What blocks and layout does a profile tab have?
  phrasing_ops: 10
  slug: charthop-profile-tab-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The query API from Charthop — 3 operation(s) for query.
  name: Charthop Query API
  phrasing_intents:
  - id: listQueryTokens
    intent: List live query tokens in an org
    question: Which live query tokens have been created in my ChartHop org?
  - id: createQuery
    intent: Create a live query token
    question: How do I create a live query token for a complex report?
  - id: expire
    intent: Expire a live query token
    question: How do I stop a live query from returning data right away?
  - id: query
    intent: Get results of a live query
    question: What does the data look like for a live query I created?
  - id: downloadIqyFile
    intent: Download an IQY file for a live query
    question: How do I export a live query's results as an IQY file for Excel?
  phrasing_ops: 5
  slug: charthop-query-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The question API from Charthop — 2 operation(s) for question.
  name: Charthop Question API
  phrasing_intents:
  - id: findQuestions
    intent: List questions in an organization
    question: What questions are set up in my organization?
  - id: createQuestion
    intent: Create a question
    question: How do I add a new question to my organization?
  - id: getQuestion
    intent: Get a question
    question: What type and values does a particular question have?
  - id: updateQuestion
    intent: Update a question
    question: Can I change the text or values of an existing question?
  - id: deleteQuestion
    intent: Delete a question
    question: How do I remove a question from my organization?
  phrasing_ops: 5
  slug: charthop-question-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The report API from Charthop — 9 operation(s) for report.
  name: Charthop Report API
  phrasing_intents:
  - id: findReports
    intent: List reports in an organization
    question: Which reports exist in my organization?
  - id: createReport
    intent: Create a report
    question: How do I create a new report from a set of charts?
  - id: bulkDelete
    intent: Delete several reports at once
    question: Can I delete many reports in one request?
  - id: bulkDuplicate
    intent: Duplicate several reports at once
    question: Can I duplicate a batch of reports together?
  - id: getReportCount
    intent: Count reports in an organization
    question: How many reports does my organization have?
  - id: getReportFromQuery
    intent: Run a timeseries query across a report
    question: Can I get time-series data from a report's charts with a query?
  - id: getReport
    intent: Get one report by id
    question: How do I fetch a single report by its id?
  - id: updateReport
    intent: Update an existing report
    question: Can I change the filter on a report that already exists?
  phrasing_ops: 12
  slug: charthop-report-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The reportChart API from Charthop — 4 operation(s) for reportchart.
  name: Charthop Report Chart API
  phrasing_intents:
  - id: getChart
    intent: Get one report chart
    question: How do I look up a single report chart in ChartHop?
  - id: updateChart
    intent: Update a report chart
    question: How do I rename or reconfigure a report chart?
  - id: deleteChart
    intent: Delete a report chart
    question: How do I delete a report chart?
  - id: findCharts
    intent: List charts in a report
    question: Which charts are in a given report?
  - id: createChart
    intent: Add a chart to a report
    question: How do I add a new chart to a report?
  - id: cloneChart
    intent: Clone a chart in a report
    question: How do I copy a chart into a report with a new label?
  - id: exportChartData
    intent: Export a chart's data
    question: How do I download the data behind a report chart?
  phrasing_ops: 7
  slug: charthop-reportchart-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The role API from Charthop — 4 operation(s) for role.
  name: Charthop Role API
  phrasing_intents:
  - id: findRoles
    intent: List roles in an organization
    question: What roles exist in my organization?
  - id: createRole
    intent: Create a role
    question: How do I create a new role for my organization?
  - id: exportRoles
    intent: Export roles to CSV
    question: Can I download my organization's roles as a CSV?
  - id: getRole
    intent: Get a role
    question: What are the details of one role?
  - id: updateRole
    intent: Update a role
    question: Can I rename an existing role?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role?
  - id: copyRole
    intent: Copy a role
    question: Can I duplicate an existing role?
  phrasing_ops: 7
  slug: charthop-role-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The saml API from Charthop — 3 operation(s) for saml.
  name: Charthop Saml API
  phrasing_intents:
  - id: uploadXmlCertificate
    intent: Upload an org's SAML XML certificate
    question: How do I upload a new SAML XML certificate for my org?
  - id: getXmlCertificate
    intent: Download an org's SAML XML certificate
    question: How do I download the SAML XML certificate for my identity provider?
  - id: sso
    intent: Send a SAML response to log in
    question: How do I send a SAML response to sign a user in?
  - id: redirectToIdp
    intent: Redirect to an identity provider
    question: How do I send a user to their identity provider to log in?
  phrasing_ops: 4
  slug: charthop-saml-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The scenario API from Charthop — 13 operation(s) for scenario.
  name: Charthop Scenario API
  phrasing_intents:
  - id: findScenarios
    intent: List an organization's scenarios
    question: What scenarios exist in my organization?
  - id: createScenario
    intent: Create a scenario
    question: How do I create a new scenario?
  - id: bulkArchiveScenarios
    intent: Archive several scenarios at once
    question: Can I archive multiple scenarios in one request?
  - id: bulkDeleteScenarios
    intent: Permanently delete several scenarios
    question: Can I delete several scenarios in one request?
  - id: bulkUnarchiveScenarios
    intent: Restore several archived scenarios
    question: Can I unarchive multiple scenarios at once?
  - id: getScenario
    intent: Get a scenario
    question: How do I look up one scenario by id?
  - id: updateScenario
    intent: Update a scenario
    question: How do I rename or change a scenario's status?
  - id: deleteScenario
    intent: Delete a scenario
    question: How do I permanently delete a scenario?
  phrasing_ops: 16
  slug: charthop-scenario-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The search API from Charthop — 1 operation(s) for search.
  name: Charthop Search API
  phrasing_intents:
  - id: searchOrgData
    intent: Search people, jobs and other entities
    question: How do I find a person by name in ChartHop?
  phrasing_ops: 1
  slug: charthop-search-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The signature-request API from Charthop — 9 operation(s) for signature-request.
  name: Charthop Signature Request API
  phrasing_intents:
  - id: findSignatureRequests
    intent: List signature requests
    question: Who has been asked to sign a document in ChartHop?
  - id: getSignatureRequestForFile
    intent: Get a signature request on a file
    question: What signature requests exist on a specific file?
  - id: createSignatureRequestForFile
    intent: Request signatures on a file
    question: How do I ask several people to sign a document?
  - id: getSignatureRequestUsage
    intent: Check signature request usage
    question: How many signature requests has my organization used?
  - id: getSignatureRequest
    intent: Get a signature request
    question: Has a particular signature request been signed yet?
  - id: cancelSignatureRequest
    intent: Cancel a signature request
    question: How do I withdraw a signature request?
  - id: declineSignatureRequest
    intent: Decline a signature request
    question: How do I refuse to sign a document?
  - id: getSignatureRequestExternalUrl
    intent: Get a signing URL for a signature request
    question: Can I send someone an external link to sign a document?
  phrasing_ops: 10
  slug: charthop-signature-request-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The status API from Charthop — 1 operation(s) for status.
  name: Charthop Status API
  phrasing_intents:
  - id: isOk
    intent: Check whether the ChartHop API is up
    question: Is the ChartHop API up and responding right now?
  phrasing_ops: 1
  slug: charthop-status-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The stock API from Charthop — 3 operation(s) for stock.
  name: Charthop Stock API
  phrasing_intents:
  - id: findStockPrices
    intent: Get stock price history
    question: What has the stock price history looked like for a company?
  - id: deleteStockPrice
    intent: Delete a stock price entry
    question: How do I remove a stock price entry?
  - id: getStockPrice
    intent: Get a stock price for a date
    question: What was the stock price on a particular date?
  - id: upsertStock
    intent: Set or update a stock price
    question: How do I set the stock price for a date?
  phrasing_ops: 4
  slug: charthop-stock-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The stockgrant API from Charthop — 2 operation(s) for stockgrant.
  name: Charthop Stockgrant API
  phrasing_intents:
  - id: findStockGrants
    intent: List stock grants
    question: Which stock grants has a person received?
  - id: getStockGrant
    intent: Get a stock grant
    question: What are the details of one stock grant?
  phrasing_ops: 2
  slug: charthop-stockgrant-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The stripe API from Charthop — 4 operation(s) for stripe.
  name: Charthop Stripe API
  phrasing_intents:
  - id: findStripePlans
    intent: List billing plans from Stripe
    question: Which billing plans are available in Stripe?
  - id: findStripeProducts
    intent: List products from Stripe
    question: What products are listed in Stripe?
  - id: getStripeProduct
    intent: Get a Stripe product
    question: How do I look up one product by its Stripe id?
  - id: getSetupIntent
    intent: Create a Stripe setup intent
    question: How do I create a setup intent for a payment method?
  phrasing_ops: 4
  slug: charthop-stripe-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The table API from Charthop — 10 operation(s) for table.
  name: Charthop Table API
  phrasing_intents:
  - id: findTables
    intent: List tables in an organization
    question: What tables exist in my ChartHop organization?
  - id: createTable
    intent: Create a table
    question: How do I create a new table in ChartHop?
  - id: getTable
    intent: Get a table
    question: What are the settings of one table?
  - id: updateTable
    intent: Update a table
    question: Can I rename an existing table?
  - id: deleteTable
    intent: Delete a table
    question: How do I delete a table?
  - id: findRows
    intent: List all rows in a table
    question: How do I pull every row out of a table?
  - id: upsertRow
    intent: Create or update a row
    question: How do I add a row to a table or update it if it exists?
  - id: getRow
    intent: Get one row from a table
    question: How do I read a single row from a table by its key value?
  phrasing_ops: 16
  slug: charthop-table-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The task API from Charthop — 10 operation(s) for task.
  name: Charthop Task API
  phrasing_intents:
  - id: findTasks
    intent: List all tasks in an organization
    question: What tasks exist across my whole organization?
  - id: createTask
    intent: Create a task for a user
    question: How do I assign a task to someone?
  - id: bulkDeleteTasks
    intent: Bulk delete tasks
    question: Can I delete many tasks at once?
  - id: getMyTasks
    intent: List tasks assigned to me
    question: What tasks are assigned to me?
  - id: queryTasks
    intent: Query tasks across assessments
    question: Can I query tasks across assessments with filters?
  - id: remindTasks
    intent: Remind someone of a task
    question: How do I send a reminder for a task?
  - id: removeFormFromAssessment
    intent: Remove a form from an assessment
    question: How do I take a form off an assessment?
  - id: updateTask
    intent: Update a task's status or due date
    question: How do I change a task's due date?
  phrasing_ops: 12
  slug: charthop-task-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The task-config API from Charthop — 2 operation(s) for task-config.
  name: Charthop Task Config API
  phrasing_intents:
  - id: findTaskConfigs
    intent: List task configs for an org
    question: How do I see all the task configs set up for my org?
  - id: createTaskConfig
    intent: Create a task config
    question: How do I create a task config that assignees can skip?
  - id: getTaskConfig
    intent: Get a task config
    question: What type and past-due action does a given task config have?
  - id: updateTaskConfig
    intent: Update a task config
    question: How do I change the due date on an existing task config?
  phrasing_ops: 4
  slug: charthop-task-config-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The template API from Charthop — 10 operation(s) for template.
  name: Charthop Template API
  phrasing_intents:
  - id: findTemplates
    intent: List document templates in an organization
    question: What document templates exist in my organization?
  - id: createTemplate
    intent: Create a document template
    question: How do I create a new document template from a PDF file?
  - id: bulkDeleteTemplates
    intent: Delete several templates at once
    question: Can I delete multiple templates in one request?
  - id: bulkDuplicateTemplates
    intent: Duplicate several templates at once
    question: Can I duplicate many templates in one request?
  - id: createEmailTemplate
    intent: Create an email template
    question: How do I create an email template for sending documents?
  - id: getEmailTemplate
    intent: Get an email template by name
    question: How do I fetch an email template by its name?
  - id: deleteEmailTemplate
    intent: Delete an email template
    question: How do I delete an email template?
  - id: updateEmailTemplate
    intent: Update an email template
    question: How do I change the content of an existing email template?
  phrasing_ops: 15
  slug: charthop-template-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The Time off ledger API from Charthop — 4 operation(s) for time off ledger.
  name: Charthop Time off ledger API
  phrasing_intents:
  - id: createLedgerEntry
    intent: Add an entry to the time off ledger
    question: How do I record time off that a person has taken in the ledger?
  - id: queryTimeOff
    intent: Get time off ledger entries
    question: How do I see a person's time off entries over a date range?
  - id: exportTimeOffLedger
    intent: Export the time off ledger
    question: How do I export time off ledger entries for payroll?
  - id: getLedgerEntry
    intent: Get a time off ledger entry
    question: What does a specific time off ledger entry contain?
  - id: deleteLedgerEntry
    intent: Delete a time off ledger entry
    question: How do I remove a time off ledger entry?
  phrasing_ops: 5
  slug: charthop-time-off-ledger-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The timeoffAdjustment API from Charthop — 2 operation(s) for timeoffadjustment.
  name: Charthop Timeoff Adjustment API
  phrasing_intents:
  - id: listAdjustments
    intent: List time off balance adjustments
    question: Which employees have had their time off balances adjusted?
  - id: createAdjustment
    intent: Adjust an employee's time off balance
    question: How do I add days to an employee's time off balance?
  - id: getAdjustment
    intent: Look up a time-off adjustment
    question: Who was a specific time-off balance adjustment made for?
  - id: updateAdjustment
    intent: Change an existing time off adjustment
    question: Can I change the number of days on an existing time off adjustment?
  - id: deleteAdjustment
    intent: Delete a time-off adjustment
    question: Can I remove a time-off balance adjustment?
  phrasing_ops: 5
  slug: charthop-timeoffadjustment-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The timeOffPolicy API from Charthop — 7 operation(s) for timeoffpolicy.
  name: Charthop Time Off Policy API
  phrasing_intents:
  - id: createTimeOffPolicy
    intent: Create a time off policy
    question: How do I create a new leave policy for my organization?
  - id: findTimeOffPolicies
    intent: List time off policies
    question: Which time off policies exist in my organization?
  - id: findTimeOffPolicyBalances
    intent: Get leave balances for a policy
    question: How many leave days does a policy have left on a given date?
  - id: findTimeOffPolicyBalancesForPerson
    intent: Get a person's leave balances
    question: How much leave does a specific employee have under each policy?
  - id: updateTimeOffPolicyBalances
    intent: Adjust leave balances for a policy
    question: How do I add or remove leave days for a group of people on a policy?
  - id: getTimeOffPolicy
    intent: Get a time off policy
    question: What are the settings of one leave policy?
  - id: updateTimeOffPolicy
    intent: Update a time off policy
    question: How do I change the annual allocation on an existing leave policy?
  - id: deleteTimeOffPolicy
    intent: Delete a time off policy
    question: How do I delete a leave policy?
  phrasing_ops: 10
  slug: charthop-timeoffpolicy-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The transcript API from Charthop — 5 operation(s) for transcript.
  name: Charthop Transcript API
  phrasing_intents:
  - id: findTranscripts
    intent: List meeting transcripts
    question: Which meeting recordings have been imported into ChartHop?
  - id: createTranscript
    intent: Import a meeting transcript
    question: How do I import a recorded meeting transcript into ChartHop?
  - id: importTranscripts
    intent: Import transcripts from a JSONL file
    question: Can I bulk import meeting transcripts from a JSONL file?
  - id: importTranscriptsWithFilePath
    intent: Import transcripts from a stored JSONL file path
    question: Can I import transcripts from a JSONL file that's already stored in the system?
  - id: getTranscript
    intent: Get a meeting transcript
    question: What are the details of one imported transcript?
  - id: updateTranscript
    intent: Update a meeting transcript
    question: Can I edit the summary or attendees of an imported transcript?
  - id: deleteTranscript
    intent: Delete a meeting transcript
    question: How do I remove a transcript I imported by mistake?
  - id: getTranscriptContent
    intent: Get a transcript's speaker lines
    question: Who said what in a meeting transcript?
  phrasing_ops: 8
  slug: charthop-transcript-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The usage API from Charthop — 2 operation(s) for usage.
  name: Charthop Usage API
  phrasing_intents:
  - id: recordUpgradeInterest
    intent: Record interest in upgrading to a paid plan
    question: How do I signal that my org wants to upgrade to a paid plan?
  - id: recordUsage
    intent: Record usage of a product feature
    question: How do I track usage of a feature like reporting or analytics?
  phrasing_ops: 2
  slug: charthop-usage-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The user API from Charthop — 15 operation(s) for user.
  name: Charthop User API
  phrasing_intents:
  - id: findUsers
    intent: Find users in an organization
    question: How do I find all users in one org?
  - id: createUser
    intent: Create a new user
    question: How do I add a new person to ChartHop?
  - id: assignUsers
    intent: Assign roles to many users at once
    question: How do I give a role to several users in one request?
  - id: countUsers
    intent: Count users by invite status
    question: How many users in an org are still invited versus joined?
  - id: getUserByEmail
    intent: Look up a user by email
    question: How do I find a user's profile from their email address?
  - id: createUsers
    intent: Invite new users to ChartHop
    question: How do I invite several new people to my ChartHop account at once?
  - id: getUserLoginOption
    intent: Get login options for a user
    question: How do I see what login options a user has, like SSO?
  - id: getMe
    intent: Get the current user
    question: Who am I logged in as?
  phrasing_ops: 17
  slug: charthop-user-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The webauthn API from Charthop — 5 operation(s) for webauthn.
  name: Charthop Webauthn API
  phrasing_intents:
  - id: listRegisteredCredentials
    intent: List my registered WebAuthn security keys
    question: Which physical security keys are registered to my account?
  - id: startRegisterWebAuthn
    intent: Check for an existing WebAuthn key
    question: Is there already a WebAuthn key registered to my account?
  - id: completeRegisterWebAuthn
    intent: Register a WebAuthn security key
    question: How do I register a new physical security key?
  - id: deleteRegisteredCredentials
    intent: Delete WebAuthn keys by email
    question: Can I remove all WebAuthn keys registered to a given email?
  - id: startVerifyWebAuthn
    intent: Check for an existing WebAuthn key for sign-in
    question: Is there a WebAuthn key on file for my account before I sign in?
  - id: completeVerifyWebAuthn
    intent: Verify a WebAuthn security key
    question: How do I verify a physical security key during sign-in?
  - id: deleteRegisteredCredentialById
    intent: Delete a WebAuthn key by ID
    question: Can I remove one specific WebAuthn key by its ID?
  phrasing_ops: 7
  slug: charthop-webauthn-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The well-known API from Charthop — 6 operation(s) for well-known.
  name: Charthop Well Known API
  phrasing_intents:
  - id: authorizationServerMetadata
    intent: Get OAuth authorization server metadata
    question: Where is the OAuth authorization server endpoint for my ChartHop org?
  - id: mcpAuthorizationServerMetadataNoOrg
    intent: Get agent MCP auth server metadata (no org)
    question: What authorization server URL should an agent app use when it has no org?
  - id: mcpAuthorizationServerMetadata
    intent: Get an agent's OAuth authorization server metadata
    question: Where is the authorization server endpoint for an agent app in my org?
  - id: mcpProtectedResourceMetadataNoOrg
    intent: Get agent MCP protected resource metadata (no org)
    question: Where is the protected resource endpoint for an agent app without an org?
  - id: mcpProtectedResourceMetadata
    intent: Get an agent's OAuth protected resource metadata
    question: Where is the protected resource metadata endpoint for an agent app?
  - id: getSecurityTxt
    intent: Get the security.txt file
    question: Where is the security.txt file for reporting vulnerabilities?
  phrasing_ops: 6
  slug: charthop-well-known-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The oauth API from Charthop — 17 operation(s) for oauth.
  name: Charthop OAUTH API
  phrasing_intents:
  - id: handleRedirect
    intent: Complete an OAuth2 redirect for an app
    question: How does an app finish the OAuth2 flow after a user grants access?
  - id: issueAccessTokenFromCredentials
    intent: Get an access token from a username and password
    question: How can an app authenticate a user with their username and password?
  - id: join
    intent: Get a JOIN token for new user operations
    question: What is a JOIN token and how do I get one?
  - id: issueAccessTokenFromLoginToken
    intent: Get an access token from a login token
    question: How do I exchange a magic-link login token for an access token?
  - id: approveMcpGrant
    intent: Approve an MCP authorization grant
    question: How does an app approve an MCP authorization grant and get an authorization code?
  - id: getMcpGrantInfo
    intent: Describe a pending MCP authorization grant
    question: What does a pending MCP authorization grant look like before it is approved?
  - id: getOauthConnectUri
    intent: Get the OAuth connect URI for an app
    question: Where should a user be sent to start the OAuth flow for an app?
  - id: getAppOauthConnection
    intent: Check whether an app has an org-level OAuth connection
    question: Is there an active org-level OAuth connection for an app installation?
  phrasing_ops: 19
  slug: charthop-oauth-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The App Config API from Charthop — 3 operation(s) for app config.
  name: Charthop App Config API
  phrasing_intents:
  - id: createAppConfig
    intent: Create an app configuration
    question: How do I set up default field mappings for an app?
  - id: getAppConfig
    intent: Get an app's default config
    question: What are the default field mappings for an app?
  - id: getCombinedAppConfig
    intent: Get a user's app config
    question: How do I read the app configuration a user has overridden?
  - id: updateAppConfig
    intent: Update a user's app config
    question: How do I change the field mappings a user has overridden?
  phrasing_ops: 4
  slug: charthop-app-config-api
- baseURL: https://api.charthop.com
  baseurl_source: declared
  description: The Time Off API from Charthop — 6 operation(s) for time off.
  name: Charthop Time Off API
  phrasing_intents:
  - id: findTimeOff
    intent: List time off requests
    question: How do I see all time off requests in an org?
  - id: createTimeOff
    intent: Request time off for a person
    question: How do I request a vacation or leave for an employee?
  - id: requestTimeOff
    intent: Request leave on behalf of a person
    question: How does a person request vacation through the API?
  - id: validateRequest
    intent: Validate a leave request before submitting
    question: Can I check whether a leave request would be valid before creating it?
  - id: getTimeOff
    intent: Get one time off request
    question: How do I look up a single leave request by ID?
  - id: updateTimeOff
    intent: Update a time off request
    question: How do I change the dates on a leave request?
  - id: deleteTimeOff
    intent: Delete a time off request
    question: How do I cancel a leave request I created?
  - id: approveTimeOff
    intent: Approve a pending leave request
    question: How do I approve a pending vacation request?
  phrasing_ops: 9
  slug: charthop-time-off-api
artifact_total: 186
asyncapis:
- description: ''
  name: Charthop Events Webhooks
  slug: charthop-events-webhooks
collections:
- collection_type: open
  name: ChartHop access API
  slug: open-charthop-access-api
- collection_type: open
  name: ChartHop access action API
  slug: open-charthop-action-api
- collection_type: open
  name: ChartHop access ai API
  slug: open-charthop-ai-api
- collection_type: open
  name: ChartHop access ai-credit-limit API
  slug: open-charthop-ai-credit-limit-api
- collection_type: open
  name: ChartHop access ai-hint API
  slug: open-charthop-ai-hint-api
- collection_type: open
  name: ChartHop access ai-prompt API
  slug: open-charthop-ai-prompt-api
- collection_type: open
  name: ChartHop access app API
  slug: open-charthop-app-api
- collection_type: open
  name: ChartHop access appConfig API
  slug: open-charthop-appconfig-api
- collection_type: open
  name: ChartHop access approval API
  slug: open-charthop-approval-api
- collection_type: open
  name: ChartHop access approval-delegate API
  slug: open-charthop-approval-delegate-api
- collection_type: open
  name: ChartHop access approval-request API
  slug: open-charthop-approval-request-api
- collection_type: open
  name: ChartHop access assessment API
  slug: open-charthop-assessment-api
- collection_type: open
  name: ChartHop access band API
  slug: open-charthop-band-api
- collection_type: open
  name: ChartHop access billing API
  slug: open-charthop-billing-api
- collection_type: open
  name: ChartHop access budget API
  slug: open-charthop-budget-api
- collection_type: open
  name: ChartHop access budget-pool API
  slug: open-charthop-budget-pool-api
- collection_type: open
  name: ChartHop access calendar API
  slug: open-charthop-calendar-api
- collection_type: open
  name: ChartHop access category API
  slug: open-charthop-category-api
- collection_type: open
  name: ChartHop access category-sort API
  slug: open-charthop-category-sort-api
- collection_type: open
  name: ChartHop access change API
  slug: open-charthop-change-api
- collection_type: open
  name: ChartHop access comment API
  slug: open-charthop-comment-api
- collection_type: open
  name: ChartHop access content API
  slug: open-charthop-content-api
- collection_type: open
  name: ChartHop access customer API
  slug: open-charthop-customer-api
- collection_type: open
  name: ChartHop access data-view API
  slug: open-charthop-data-view-api
- collection_type: open
  name: ChartHop access email-template API
  slug: open-charthop-email-template-api
- collection_type: open
  name: ChartHop access event API
  slug: open-charthop-event-api
- collection_type: open
  name: ChartHop access exchange-rate API
  slug: open-charthop-exchange-rate-api
- collection_type: open
  name: ChartHop access export API
  slug: open-charthop-export-api
- collection_type: open
  name: ChartHop access expression API
  slug: open-charthop-expression-api
- collection_type: open
  name: ChartHop access field API
  slug: open-charthop-field-api
- collection_type: open
  name: ChartHop access file API
  slug: open-charthop-file-api
- collection_type: open
  name: ChartHop access form API
  slug: open-charthop-form-api
- collection_type: open
  name: ChartHop access form-response API
  slug: open-charthop-form-response-api
- collection_type: open
  name: ChartHop access goal API
  slug: open-charthop-goal-api
- collection_type: open
  name: ChartHop access goal-type API
  slug: open-charthop-goal-type-api
- collection_type: open
  name: ChartHop access goalProgress API
  slug: open-charthop-goalprogress-api
- collection_type: open
  name: ChartHop access goalTarget API
  slug: open-charthop-goaltarget-api
- collection_type: open
  name: ChartHop access group API
  slug: open-charthop-group-api
- collection_type: open
  name: ChartHop access group-type API
  slug: open-charthop-group-type-api
- collection_type: open
  name: ChartHop access guideline API
  slug: open-charthop-guideline-api
- collection_type: open
  name: ChartHop access import API
  slug: open-charthop-import-api
- collection_type: open
  name: ChartHop access job API
  slug: open-charthop-job-api
- collection_type: open
  name: ChartHop access job-code API
  slug: open-charthop-job-code-api
- collection_type: open
  name: ChartHop access job-level API
  slug: open-charthop-job-level-api
- collection_type: open
  name: ChartHop access legalDoc API
  slug: open-charthop-legaldoc-api
- collection_type: open
  name: ChartHop access mcp API
  slug: open-charthop-mcp-api
- collection_type: open
  name: ChartHop access media API
  slug: open-charthop-media-api
- collection_type: open
  name: ChartHop access message API
  slug: open-charthop-message-api
- collection_type: open
  name: ChartHop access metric API
  slug: open-charthop-metric-api
- collection_type: open
  name: ChartHop access multiplier API
  slug: open-charthop-multiplier-api
- collection_type: open
  name: ChartHop access notification API
  slug: open-charthop-notification-api
- collection_type: open
  name: ChartHop access oauth API
  slug: open-charthop-oauth-api
- collection_type: open
  name: ChartHop access org API
  slug: open-charthop-org-api
- collection_type: open
  name: ChartHop access org-config API
  slug: open-charthop-org-config-api
- collection_type: open
  name: ChartHop access person API
  slug: open-charthop-person-api
- collection_type: open
  name: ChartHop access policy API
  slug: open-charthop-policy-api
- collection_type: open
  name: ChartHop access preload API
  slug: open-charthop-preload-api
- collection_type: open
  name: ChartHop access process API
  slug: open-charthop-process-api
- collection_type: open
  name: ChartHop access product API
  slug: open-charthop-product-api
- collection_type: open
  name: ChartHop access profile-tab API
  slug: open-charthop-profile-tab-api
- collection_type: open
  name: ChartHop access query API
  slug: open-charthop-query-api
- collection_type: open
  name: ChartHop access question API
  slug: open-charthop-question-api
- collection_type: open
  name: ChartHop access report API
  slug: open-charthop-report-api
- collection_type: open
  name: ChartHop access reportChart API
  slug: open-charthop-reportchart-api
- collection_type: open
  name: ChartHop access role API
  slug: open-charthop-role-api
- collection_type: open
  name: ChartHop access saml API
  slug: open-charthop-saml-api
- collection_type: open
  name: ChartHop access scenario API
  slug: open-charthop-scenario-api
- collection_type: open
  name: ChartHop access search API
  slug: open-charthop-search-api
- collection_type: open
  name: ChartHop access signature-request API
  slug: open-charthop-signature-request-api
- collection_type: open
  name: ChartHop access status API
  slug: open-charthop-status-api
- collection_type: open
  name: ChartHop access stock API
  slug: open-charthop-stock-api
- collection_type: open
  name: ChartHop access stockgrant API
  slug: open-charthop-stockgrant-api
- collection_type: open
  name: ChartHop access stripe API
  slug: open-charthop-stripe-api
- collection_type: open
  name: ChartHop access table API
  slug: open-charthop-table-api
- collection_type: open
  name: ChartHop access task API
  slug: open-charthop-task-api
- collection_type: open
  name: ChartHop access task-config API
  slug: open-charthop-task-config-api
- collection_type: open
  name: ChartHop access template API
  slug: open-charthop-template-api
- collection_type: open
  name: ChartHop access Time off ledger API
  slug: open-charthop-time-off-ledger-api
- collection_type: open
  name: ChartHop access timeoff API
  slug: open-charthop-timeoff-api
- collection_type: open
  name: ChartHop access timeoffAdjustment API
  slug: open-charthop-timeoffadjustment-api
- collection_type: open
  name: ChartHop access timeOffPolicy API
  slug: open-charthop-timeoffpolicy-api
- collection_type: open
  name: ChartHop access transcript API
  slug: open-charthop-transcript-api
- collection_type: open
  name: ChartHop access usage API
  slug: open-charthop-usage-api
- collection_type: open
  name: ChartHop access user API
  slug: open-charthop-user-api
- collection_type: open
  name: ChartHop access webauthn API
  slug: open-charthop-webauthn-api
- collection_type: open
  name: ChartHop access well-known API
  slug: open-charthop-well-known-api
common:
- group: commercial
  href: https://artifacts.apis.io/charthop/plans/charthop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charthop-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/charthop/capabilities/charthop-capability-edges.yml
  title: Charthop Business Capability Map
  type: CapabilityMap
  url: capabilities/charthop-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.charthop.com/charthop-for-developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.charthop.com/developer-basics
- group: docs
  title: ''
  type: APIReference
  url: https://api.charthop.com/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.charthop.com/developer-basics
- group: auth
  href: https://artifacts.apis.io/charthop/authentication/charthop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/charthop-authentication.yml
- group: agent
  href: https://artifacts.apis.io/charthop/mcp/charthop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/charthop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/charthop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/charthop/asyncapi/charthop-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/charthop-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/charthop/conventions/charthop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/charthop-conventions.yml
- group: design
  href: https://artifacts.apis.io/charthop/errors/charthop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/charthop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/charthop/data-model/charthop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/charthop-data-model.yml
- group: design
  href: https://artifacts.apis.io/charthop/conformance/charthop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/charthop-conformance.yml
- group: design
  href: https://artifacts.apis.io/charthop/lifecycle/charthop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/charthop-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.charthop.com
- group: operate
  href: https://artifacts.apis.io/charthop/changelog/charthop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/charthop-changelog.yml
- group: other
  href: https://artifacts.apis.io/charthop/overlays/charthop-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/charthop-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/charthop/llms/charthop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/charthop-llms.txt
- group: agent
  href: https://artifacts.apis.io/charthop/well-known/charthop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/charthop-well-known.yml
- group: auth
  href: https://artifacts.apis.io/charthop/well-known/charthop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/charthop-security.txt
- group: agent
  href: https://artifacts.apis.io/charthop/agentic-access/charthop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/charthop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/charthop/security/charthop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/charthop-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://api.charthop.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/charthop/security/charthop-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/charthop-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.charthop.com/
- group: auth
  href: https://artifacts.apis.io/charthop/security/charthop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charthop-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/charthop
- group: operate
  title: ''
  type: Support
  url: https://docs.charthop.com/
- group: company
  title: ''
  type: Blog
  url: https://www.charthop.com/content-type/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.charthop.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.charthop.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.charthop.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.charthop.com
- group: other
  href: https://artifacts.apis.io/charthop/privacy/charthop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charthop-privacy-policy.yml
created: '2026-07-17'
description: ChartHop is an AI-powered people-analytics and workforce-planning platform that unifies HR, finance, and business data in a single system so HR and finance teams can run headcount planning, compensation cycles, performance and goals, engagement, and org reporting without spreadsheets. ChartHop exposes an extensible REST API (738 operations, Swagger 2.0) that reads and updates the entire org graph — people, jobs, groups, compensation, goals, forms, time off, approvals, and more — plus a webhook/event system and a first-party MCP server (JSON-RPC 2.0 over Streamable HTTP, OAuth 2.1 + PKCE) for AI agents. Added to the API Evangelist network as an a16z / Cowboy Ventures portfolio company and enriched from its live developer surface.
finops:
- has_sources: true
  method: derived
  name: Charthop Finops
  primary_unit: employee
  service_category: ''
  slug: charthop-finops
  template: false
image: https://cdn.prod.website-files.com/660705f9180be6a0b53d847b/667b5ad31adfa64d1e3b27e3_ChartHop-favicon-violet-01%20(1).png
layout: provider
mcp_servers:
- description: ChartHop ships a first-party MCP server built into its REST API. The MCP message endpoint speaks JSON-RPC 2.0 over Streamable HTTP and is authorized with OAuth 2.1 (authorization_code + PKCE S256, dyn
  name: Charthop MCP Server
  slug: charthop
modified: '2026-07-18'
name: Charthop
nav: Providers
network: true
overview: 'Charthop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 87 APIs, including Access API, Action API, AI API, and 84 more. Tagged areas include Company, Human Resources, People Analytics, HRIS, and Workforce Planning.


  The Charthop catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Charthop''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 28 more developer resources.'
plans:
- name: Charthop Plans Pricing
  plan_count: 9
  slug: charthop-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Charthop API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 11
  slug: charthop-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 18.8
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.45
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 47.9
    developer_ergonomics: 57.6
    discoverability: 68.3
    operational_transparency: 45.2
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 87
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/charthop/charthop-2026-07-25T205113.png
security:
- kind: authentication
  name: Charthop Authentication
  slug: charthop-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Charthop Domain Security
  slug: charthop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Charthop Vulnerability Disclosure
  slug: charthop-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Charthop Trust Center
  slug: charthop-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Manage the ChartHop people roster
  slug: charthop-manage-people
  url: https://artifacts.apis.io/charthop/skills/charthop-manage-people.md
- name: Run a ChartHop compensation review
  slug: charthop-run-comp-review
  url: https://artifacts.apis.io/charthop/skills/charthop-run-comp-review.md
- name: Track goals and progress in ChartHop
  slug: charthop-track-goals
  url: https://artifacts.apis.io/charthop/skills/charthop-track-goals.md
slug: charthop
tags:
- Company
- Human Resources
- People Analytics
- HRIS
- Workforce Planning
- Compensation
- Org Chart
- MCP
website: https://www.charthop.com
---
