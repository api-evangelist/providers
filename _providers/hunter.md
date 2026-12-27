---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 0
  name: Hunter Agentic Access
  operation_count: 182
  slug: hunter-agentic-access
  summary_line: 182 operations · 110 acting
api_count: 1
apis:
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: Retrieve account information and usage statistics.
  name: Hunter Account API
  phrasing_intents:
  - id: getAccount
    intent: Check my account plan and usage
    question: How many searches and verifications do I have left on my Hunter plan?
  phrasing_ops: 1
  slug: hunter-account-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: Manage email sequences and recipients.
  name: Hunter Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List my email campaigns
    question: How do I see all the email sequences in my Hunter account?
  - id: listCampaignRecipients
    intent: List the recipients of a campaign
    question: Who is enrolled as a recipient in a particular campaign?
  - id: addCampaignRecipients
    intent: Add recipients to a campaign
    question: How do I enroll new people into an email sequence?
  - id: removeCampaignRecipients
    intent: Cancel scheduled emails for campaign recipients
    question: How do I stop a campaign from sending any more emails to certain people?
  - id: startCampaign
    intent: Start an email campaign
    question: How do I kick off sending for an email sequence?
  phrasing_ops: 5
  slug: hunter-campaigns-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: Find companies matching criteria using natural language or filters.
  name: Hunter Discover API
  phrasing_intents:
  - id: discoverCompanies
    intent: Find companies matching my ideal customer profile
    question: How do I find companies that fit my ideal customer profile?
  phrasing_ops: 1
  slug: hunter-discover-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: Manage leads stored in Hunter.
  name: Hunter Leads API
  phrasing_intents:
  - id: listLeads
    intent: List the leads saved in my account
    question: How do I pull every lead I've saved in Hunter?
  - id: createLead
    intent: Create a new lead
    question: How do I add a brand-new prospect to my leads?
  - id: upsertLeads
    intent: Create a lead or update it if the email exists
    question: Can I save a lead without creating a duplicate if that email is already in the list?
  - id: getLead
    intent: Get the details of one lead
    question: How can I look up everything stored on a single lead by its ID?
  - id: replaceLead
    intent: Update an existing lead by ID
    question: How do I change the job title or company on a lead I already saved?
  - id: deleteLead
    intent: Delete a lead
    question: How do I permanently remove a lead from my account?
  phrasing_ops: 6
  slug: hunter-leads-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The API Keys API from Hunter — 2 operation(s) for api keys.
  name: Hunter API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created on Hunter?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: updateApiKey
    intent: Update an API key
    question: Can I rename or relabel an existing API key?
  - id: replaceApiKey
    intent: Replace an API key
    question: How do I rotate an API key by replacing it with a new one?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 5
  slug: hunter-api-keys-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Companies API from Hunter — 8 operation(s) for companies.
  name: Hunter Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List saved companies
    question: Which companies have I saved in Hunter?
  - id: createCompany
    intent: Save a company
    question: How do I add a company to my Hunter account?
  - id: getCompany
    intent: Get a saved company
    question: What details are stored for one saved company?
  - id: deleteCompany
    intent: Delete a saved company
    question: How do I remove a company from my account?
  - id: moveCompaniesBulk
    intent: Move companies to another list
    question: Can I move several saved companies to a different list at once?
  - id: copyCompaniesBulk
    intent: Copy companies to another list
    question: Is there a way to duplicate companies into another list without moving them?
  - id: deleteCompaniesBulk
    intent: Delete companies in bulk
    question: How do I delete many companies from my account at once?
  - id: tagCompaniesBulk
    intent: Tag companies in bulk
    question: Can I tag several companies at once?
  phrasing_ops: 10
  slug: hunter-companies-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Connected Apps API from Hunter — 3 operation(s) for connected apps.
  name: Hunter Connected Apps API
  phrasing_intents:
  - id: listConnectedApps
    intent: List apps connected to my account
    question: Which apps have connected to my Hunter account?
  - id: getConnectedApp
    intent: Get one connected app
    question: What details are stored for one connected app?
  - id: pushToConnectedApp
    intent: Push data to a connected app
    question: How do I send data to an app connected to my account?
  phrasing_ops: 3
  slug: hunter-connected-apps-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Email Accounts API from Hunter — 7 operation(s) for email accounts.
  name: Hunter Email Accounts API
  phrasing_intents:
  - id: listEmailAccounts
    intent: List email accounts
    question: Which email accounts are set up on my Hunter account?
  - id: getEmailAccountCapacities
    intent: Get sending capacities of email accounts
    question: What is the sending capacity of each of my email accounts?
  - id: getEmailAccount
    intent: Get an email account
    question: What are the details of one of my email accounts?
  - id: updateEmailAccount
    intent: Update an email account
    question: Can I change just the sender name on an email account?
  - id: replaceEmailAccount
    intent: Replace an email account
    question: How do I overwrite an entire email account record?
  - id: getEmailAccountHealthReport
    intent: Get an email account's health report
    question: Is my sending account in good health?
  - id: getEmailAccountUsage
    intent: Get an email account's usage report
    question: How many emails has my sending account sent?
  - id: getEmailAccountWarmupReport
    intent: Get an email account's warmup report
    question: Has my sending account warmed up yet?
  phrasing_ops: 9
  slug: hunter-email-accounts-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Enrichment API from Hunter — 3 operation(s) for enrichment.
  name: Hunter Enrichment API
  phrasing_intents:
  - id: enrichPerson
    intent: Enrich a person's email or LinkedIn
    question: Can I look up a person's full profile from just their email?
  - id: enrichCompany
    intent: Enrich a company by domain
    question: Can I get company details from a website domain?
  - id: enrichPersonAndCompany
    intent: Enrich a person and their company together
    question: Can I enrich a person and their company in one request?
  phrasing_ops: 3
  slug: hunter-enrichment-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Feedback API from Hunter — 1 operation(s) for feedback.
  name: Hunter Feedback API
  phrasing_intents:
  - id: createFeedback
    intent: Submit product feedback
    question: How do I send feedback about the Hunter product?
  phrasing_ops: 1
  slug: hunter-feedback-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Finder API from Hunter — 8 operation(s) for finder.
  name: Hunter Finder API
  phrasing_intents:
  - id: searchDomain
    intent: Find email addresses by domain (GET)
    question: How do I find people at a company's domain with a GET request?
  - id: searchDomainWithPost
    intent: Find email addresses by domain (POST)
    question: Can I send a nested location filter in a POST body to find emails at a domain?
  - id: findEmail
    intent: Find one person's email by name or LinkedIn
    question: How do I find a single professional email address from a person's name?
  - id: countDomainEmails
    intent: Count email addresses at a domain
    question: How many email addresses does Hunter estimate exist for a domain?
  - id: countDomains
    intent: Count domains matching discovery filters
    question: How many domains match my discovery filters?
  - id: findDomain
    intent: Find a company's domain
    question: How do I find the website domain for a company name?
  - id: findDomainWithPost
    intent: Find a company's domain via POST
    question: Can I POST a company name to find its domain instead of using the GET endpoint?
  - id: revealMultiDomainSearch
    intent: Reveal emails from a multi-domain search
    question: How do I reveal the actual email addresses from a multi-domain search I ran earlier?
  phrasing_ops: 11
  slug: hunter-finder-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Lists API from Hunter — 20 operation(s) for lists.
  name: Hunter Lists API
  phrasing_intents:
  - id: listLeadLists
    intent: List lead lists
    question: Which lead lists do I have in Hunter?
  - id: createLeadList
    intent: Create a lead list
    question: How do I create a new lead list?
  - id: getLeadList
    intent: Get a lead list
    question: What leads are in a particular lead list?
  - id: updateLeadList
    intent: Update a lead list
    question: Can I change the name or description of a lead list?
  - id: replaceLeadList
    intent: Replace a lead list
    question: How do I overwrite a lead list's contents?
  - id: deleteLeadList
    intent: Delete a lead list
    question: How do I delete a lead list?
  - id: listLeadListFolders
    intent: List lead list folders
    question: Which folders hold my lead lists?
  - id: createLeadListFolder
    intent: Create a lead list folder
    question: How do I create a folder for my lead lists?
  phrasing_ops: 47
  slug: hunter-lists-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Messages API from Hunter — 1 operation(s) for messages.
  name: Hunter Messages API
  phrasing_intents:
  - id: listMessages
    intent: List sent messages
    question: Which messages have I sent?
  - id: createMessage
    intent: Send a one-off message
    question: How do I send a one-off message to a lead?
  phrasing_ops: 2
  slug: hunter-messages-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Multi-Domain Search API from Hunter — 1 operation(s) for multi-domain search.
  name: Hunter Multi-Domain Search API
  phrasing_intents:
  - id: multiDomainSearch
    intent: Search professional email addresses across many companies
    question: How do I find decision-makers at companies in a given industry?
  phrasing_ops: 1
  slug: hunter-multi-domain-search-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Sequences API from Hunter — 10 operation(s) for sequences.
  name: Hunter Sequences API
  phrasing_intents:
  - id: listSequences
    intent: List email sequences
    question: Which email sequences have I created?
  - id: createSequence
    intent: Create an email sequence
    question: How do I set up a new email sequence for outreach?
  - id: getSequence
    intent: Get an email sequence
    question: What are the settings of one email sequence?
  - id: updateSequence
    intent: Update an email sequence
    question: Can I change just the sender or subject of a sequence?
  - id: replaceSequence
    intent: Replace an email sequence
    question: How do I overwrite an entire email sequence?
  - id: deleteSequence
    intent: Delete an email sequence
    question: How do I delete an email sequence I no longer need?
  - id: listSequenceFollowUps
    intent: List a sequence's follow-up steps
    question: What follow-up steps are in a sequence?
  - id: createSequenceFollowUp
    intent: Add a follow-up step to a sequence
    question: How do I add a follow-up email to a sequence?
  phrasing_ops: 21
  slug: hunter-sequences-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Tags API from Hunter — 4 operation(s) for tags.
  name: Hunter Tags API
  phrasing_intents:
  - id: listTags
    intent: List lead tags
    question: What lead tags have I created?
  - id: createTag
    intent: Create a lead tag
    question: How do I create a new lead tag?
  - id: getTag
    intent: Get a lead tag
    question: What does one lead tag contain?
  - id: updateTag
    intent: Update a lead tag
    question: Can I rename a lead tag?
  - id: replaceTag
    intent: Replace a lead tag
    question: How do I overwrite a lead tag's name and color?
  - id: deleteTag
    intent: Delete a lead tag
    question: How do I delete a lead tag?
  - id: listCompanyTags
    intent: List company tags
    question: What company tags exist?
  - id: createCompanyTag
    intent: Create a company tag
    question: How do I create a company tag?
  phrasing_ops: 12
  slug: hunter-tags-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Team API from Hunter — 1 operation(s) for team.
  name: Hunter Team API
  phrasing_intents:
  - id: listTeamMembers
    intent: List team members
    question: Who are the members of my Hunter team?
  phrasing_ops: 1
  slug: hunter-team-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Templates API from Hunter — 2 operation(s) for templates.
  name: Hunter Templates API
  phrasing_intents:
  - id: listMessageTemplates
    intent: List saved email templates
    question: Which email templates have I saved?
  - id: createMessageTemplate
    intent: Create an email template
    question: How do I save a reusable email template?
  - id: getMessageTemplate
    intent: Get an email template
    question: What subject and body does a saved template have?
  - id: updateMessageTemplate
    intent: Update an email template
    question: Can I change just the subject of a template?
  - id: replaceMessageTemplate
    intent: Replace an email template
    question: How do I overwrite a template's subject and body in full?
  - id: deleteMessageTemplate
    intent: Delete an email template
    question: How do I delete a saved email template?
  phrasing_ops: 6
  slug: hunter-templates-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Usage API from Hunter — 2 operation(s) for usage.
  name: Hunter Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get credit usage summary
    question: How many credits have I used this month?
  - id: getUsageHistory
    intent: Get credit usage history
    question: What has my credit usage looked like over time?
  phrasing_ops: 2
  slug: hunter-usage-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Verifier API from Hunter — 2 operation(s) for verifier.
  name: Hunter Verifier API
  phrasing_intents:
  - id: verifyEmail
    intent: Check whether an email address is deliverable
    question: Is this email address actually deliverable to the recipient?
  - id: getEmailInsight
    intent: Get deliverability insight for an email address
    question: What does Hunter know about the deliverability of a specific email address?
  phrasing_ops: 2
  slug: hunter-verifier-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Views API from Hunter — 2 operation(s) for views.
  name: Hunter Views API
  phrasing_intents:
  - id: listDiscoverViews
    intent: List saved company discovery views
    question: Which saved views have I saved for searching company emails?
  - id: createDiscoverView
    intent: Save a company discovery view
    question: How do I save a company search so I can run it again later?
  - id: getDiscoverView
    intent: Get a saved company discovery view
    question: What search criteria does a particular saved discover view use?
  - id: deleteDiscoverView
    intent: Delete a saved company discovery view
    question: How do I remove a saved company discovery view?
  phrasing_ops: 4
  slug: hunter-views-api
- baseURL: https://api.hunter.io/v2
  baseurl_source: declared
  description: The Webhooks API from Hunter — 2 operation(s) for webhooks.
  name: Hunter Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are registered for my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I register a webhook to receive verification events?
  - id: deleteWebhooksCollection
    intent: Delete webhooks by identifier (legacy)
    question: Is there a legacy way to delete a webhook by its ID in the query string?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and settings does one webhook have?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change just the URL of an existing webhook?
  - id: replaceWebhook
    intent: Replace a webhook
    question: How do I overwrite a webhook's URL and settings completely?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I delete one webhook by its ID?
  phrasing_ops: 7
  slug: hunter-webhooks-api
arazzos:
- description: Check remaining search quota before running a domain search.
  name: Hunter Account-Guarded Domain Search
  slug: hunter-account-guarded-domain-search-workflow
- description: Combine person and company enrichment for an email, then upsert it as a lead.
  name: Hunter Combined Enrich and Upsert Lead
  slug: hunter-combined-enrich-upsert-lead-workflow
- description: Create a new leads list and upsert a lead into it in one flow.
  name: Hunter Create List and Add Lead
  slug: hunter-create-list-add-lead-workflow
- description: Discover a target company, search its domain, and count its emails.
  name: Hunter Discover, Search, and Count
  slug: hunter-discover-search-count-workflow
- description: Search a domain, create a list, verify the top email, and upsert it as a lead.
  name: Hunter Domain Search to Build a Verified List
  slug: hunter-domain-search-build-list-workflow
- description: Search a domain for emails, find a named person's address, then verify it.
  name: Hunter Domain Search, Find, and Verify
  slug: hunter-domain-search-find-verify-workflow
- description: Enrich a person from an email, verify the address, and save a verified lead.
  name: Hunter Enrich, Verify, and Create Lead
  slug: hunter-enrich-verify-create-lead-workflow
- description: Find a person's email, verify it, and add it to a campaign when valid.
  name: Hunter Find, Verify, and Add Campaign Recipient
  slug: hunter-find-verify-add-recipient-workflow
- description: Find a person's email, verify it, and only save a lead when it is valid.
  name: Hunter Find, Verify, and Create Lead
  slug: hunter-find-verify-create-lead-workflow
- description: Verify an email, add it to a campaign when valid, then start the campaign.
  name: Hunter Verify and Add to Campaign
  slug: hunter-verify-add-to-campaign-workflow
artifact_total: 179
asyncapis:
- description: ''
  name: Hunter Webhooks
  slug: hunter-webhooks
collections:
- collection_type: postman
  name: Hunter API
  slug: postman-hunter-api
- collection_type: open
  name: Hunter Account API
  slug: open-hunter-account-api
- collection_type: open
  name: Hunter API
  slug: open-hunter-api
- collection_type: open
  name: Hunter Account Campaigns API
  slug: open-hunter-campaigns-api
- collection_type: open
  name: Hunter Account Combined Enrichment API
  slug: open-hunter-combined-enrichment-api
- collection_type: open
  name: Hunter Account Company Enrichment API
  slug: open-hunter-company-enrichment-api
- collection_type: open
  name: Hunter Account Discover API
  slug: open-hunter-discover-api
- collection_type: open
  name: Hunter Account Domain Search API
  slug: open-hunter-domain-search-api
- collection_type: open
  name: Hunter Account Email Count API
  slug: open-hunter-email-count-api
- collection_type: open
  name: Hunter Account Email Enrichment API
  slug: open-hunter-email-enrichment-api
- collection_type: open
  name: Hunter Account Email Finder API
  slug: open-hunter-email-finder-api
- collection_type: open
  name: Hunter Account Email Verifier API
  slug: open-hunter-email-verifier-api
- collection_type: open
  name: Hunter Account Leads API
  slug: open-hunter-leads-api
- collection_type: open
  name: Hunter Account Leads Lists API
  slug: open-hunter-leads-lists-api
common:
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-combined-enrichment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-combined-enrichment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-company-enrichment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-company-enrichment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-domain-search-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-domain-search-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-email-count-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-email-count-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-email-enrichment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-email-enrichment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-email-finder-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-email-finder-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-email-verifier-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-email-verifier-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-leads-lists-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-leads-lists-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hunter/capabilities/hunter-capability-edges.yml
  title: Hunter Business Capability Map
  type: CapabilityMap
  url: capabilities/hunter-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.hunter.io/
- group: agent
  href: https://artifacts.apis.io/hunter/agentic-access/hunter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hunter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hunter/security/hunter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hunter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hunter/authentication/hunter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hunter-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hunter/overview
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-account-guarded-domain-search-workflow.yml
  title: Hunter Account-Guarded Domain Search
  type: Arazzo
  url: arazzo/hunter-account-guarded-domain-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-combined-enrich-upsert-lead-workflow.yml
  title: Hunter Combined Enrich and Upsert Lead
  type: Arazzo
  url: arazzo/hunter-combined-enrich-upsert-lead-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-create-list-add-lead-workflow.yml
  title: Hunter Create List and Add Lead
  type: Arazzo
  url: arazzo/hunter-create-list-add-lead-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-discover-search-count-workflow.yml
  title: Hunter Discover, Search, and Count
  type: Arazzo
  url: arazzo/hunter-discover-search-count-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-domain-search-build-list-workflow.yml
  title: Hunter Domain Search to Build a Verified List
  type: Arazzo
  url: arazzo/hunter-domain-search-build-list-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-domain-search-find-verify-workflow.yml
  title: Hunter Domain Search, Find, and Verify
  type: Arazzo
  url: arazzo/hunter-domain-search-find-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-enrich-verify-create-lead-workflow.yml
  title: Hunter Enrich, Verify, and Create Lead
  type: Arazzo
  url: arazzo/hunter-enrich-verify-create-lead-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-find-verify-add-recipient-workflow.yml
  title: Hunter Find, Verify, and Add Campaign Recipient
  type: Arazzo
  url: arazzo/hunter-find-verify-add-recipient-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-find-verify-create-lead-workflow.yml
  title: Hunter Find, Verify, and Create Lead
  type: Arazzo
  url: arazzo/hunter-find-verify-create-lead-workflow.yml
- group: design
  href: https://artifacts.apis.io/hunter/arazzo/hunter-verify-add-to-campaign-workflow.yml
  title: Hunter Verify and Add to Campaign
  type: Arazzo
  url: arazzo/hunter-verify-add-to-campaign-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hunterny
- group: start
  title: ''
  type: Portal
  url: https://hunter.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://hunter.io/api-documentation/v2
- group: other
  href: https://artifacts.apis.io/hunter/overlays/hunter-full-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hunter-full-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/hunter/json-schema/hunter-lead-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hunter-lead-schema.json
- group: design
  href: https://artifacts.apis.io/hunter/json-ld/hunter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hunter-context.jsonld
- group: auth
  title: ''
  type: Authentication
  url: https://hunter.io/api-documentation/v2#authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://hunter.io/api-documentation/v2#rate-limiting
- group: commercial
  title: ''
  type: Pricing
  url: https://hunter.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hunter.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hunter.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hunter.io
- group: company
  title: ''
  type: Blog
  url: https://hunter.io/blog
- group: start
  title: ''
  type: Login
  url: https://hunter.io/users/sign_in
- group: start
  title: ''
  type: Signup
  url: https://hunter.io/users/sign_up
- group: operate
  title: ''
  type: ChangeLog
  url: https://hunter.io/changelog
- group: build
  title: ''
  type: Integrations
  url: https://hunter.io/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hunter-io
- group: operate
  title: ''
  type: Contact
  url: https://hunter.io/contact
- group: operate
  title: ''
  type: Support
  url: https://help.hunter.io
- group: agent
  href: https://artifacts.apis.io/hunter/mcp/hunter-mcp.yml
  title: Hunter Remote MCP Server
  type: MCPServer
  url: mcp/hunter-mcp.yml
- group: agent
  title: Hunter Remote MCP Endpoint
  type: MCPServer
  url: https://mcp.hunter.io/mcp
- group: build
  href: https://artifacts.apis.io/hunter/mcp/hunter-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hunter-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hunter/skills/_index.yml
  title: Hunter Agent Skills (published by Hunter)
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hunter/well-known/hunter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hunter-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hunter/llms/hunter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hunter-llms.txt
- group: build
  href: https://artifacts.apis.io/hunter/packages/hunter-packages.yml
  title: ''
  type: Packages
  url: packages/hunter-packages.yml
- group: design
  href: https://artifacts.apis.io/hunter/conventions/hunter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hunter-conventions.yml
- group: design
  href: https://artifacts.apis.io/hunter/conventions/hunter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hunter-conventions.yml
- group: design
  href: https://artifacts.apis.io/hunter/errors/hunter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hunter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hunter/lifecycle/hunter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hunter-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/hunter/scopes/hunter-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hunter-scopes.yml
- group: start
  href: https://artifacts.apis.io/hunter/sandbox/hunter-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hunter-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hunter/conformance/hunter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hunter-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://help.hunter.io/en/articles/1890029-gdpr-compliance
- group: design
  href: https://artifacts.apis.io/hunter/data-model/hunter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hunter-data-model.yml
- group: design
  href: https://artifacts.apis.io/hunter/asyncapi/hunter-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hunter-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/hunter/changelog/hunter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hunter-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hunter/security/hunter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hunter-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hunter.io/security-policy
- group: commercial
  href: https://artifacts.apis.io/hunter/plans/hunter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hunter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hunter/rate-limits/hunter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hunter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hunter/finops/hunter-finops.yml
  title: ''
  type: FinOps
  url: finops/hunter-finops.yml
- group: design
  href: https://artifacts.apis.io/hunter/vocabulary/hunter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hunter-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hunter/rules/hunter-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/hunter-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/hunter/postman/hunter-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/hunter-api.postman_collection.json
- group: docs
  title: ''
  type: APIReference
  url: https://hunter.io/api-documentation/v2
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hunter.io/api
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://hunter.io/data-processing-agreement
- group: commercial
  href: https://artifacts.apis.io/hunter/terms/hunter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hunter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hunter/privacy/hunter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hunter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hunter/compliance/hunter-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hunter-compliance.yml
- group: other
  href: https://artifacts.apis.io/hunter/eligibility/hunter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hunter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hunter/ai-preferences/hunter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hunter-ai-preferences.yml
created: '2024-01-01'
description: Hunter is an email finding, verification and B2B prospecting platform. Its v2 API finds the professional email addresses associated with a company domain, predicts an address for a named person, verifies deliverability, enriches people and companies, discovers target accounts by natural-language query or structured filter, and manages the leads, lead lists and outreach sequences built from those results. Hunter also operates a first-party remote MCP server at https://mcp.hunter.io/mcp exposing roughly 100 tools, and publishes its own packaged Agent Skills, making it one of the few providers whose agent surface is wider than its documented REST contract.
examples:
- key_count: 9
  name: Hunter Account Result Example
  slug: hunter-account-result-example
- key_count: 9
  name: Hunter Campaign Example
  slug: hunter-campaign-example
- key_count: 3
  name: Hunter Campaign Recipient Example
  slug: hunter-campaign-recipient-example
- key_count: 30
  name: Hunter Company Enrichment Example
  slug: hunter-company-enrichment-example
- key_count: 12
  name: Hunter Company Geo Location Example
  slug: hunter-company-geo-location-example
- key_count: 12
  name: Hunter Discover Request Example
  slug: hunter-discover-request-example
- key_count: 3
  name: Hunter Discover Result Example
  slug: hunter-discover-result-example
- key_count: 12
  name: Hunter Domain Email Example
  slug: hunter-domain-email-example
- key_count: 7
  name: Hunter Domain Search Result Example
  slug: hunter-domain-search-result-example
- key_count: 5
  name: Hunter Email Count Result Example
  slug: hunter-email-count-result-example
- key_count: 11
  name: Hunter Email Finder Result Example
  slug: hunter-email-finder-result-example
- key_count: 14
  name: Hunter Email Verifier Result Example
  slug: hunter-email-verifier-result-example
- key_count: 1
  name: Hunter Error Example
  slug: hunter-error-example
- key_count: 7
  name: Hunter Geo Location Example
  slug: hunter-geo-location-example
- key_count: 21
  name: Hunter Lead Example
  slug: hunter-lead-example
- key_count: 15
  name: Hunter Lead Input Example
  slug: hunter-lead-input-example
- key_count: 4
  name: Hunter Leads List Example
  slug: hunter-leads-list-example
- key_count: 1
  name: Hunter Meta Example
  slug: hunter-meta-example
- key_count: 3
  name: Hunter Pagination Meta Example
  slug: hunter-pagination-meta-example
- key_count: 20
  name: Hunter Person Enrichment Example
  slug: hunter-person-enrichment-example
- key_count: 5
  name: Hunter Source Example
  slug: hunter-source-example
- key_count: 2
  name: Hunter Usage Counter Example
  slug: hunter-usage-counter-example
- key_count: 2
  name: Hunter Verification Status Example
  slug: hunter-verification-status-example
features:
- description: Find all email addresses associated with a domain name along with confidence scores and sources.
  name: Domain Search
- description: Generate the most likely email address for a person given their name and company domain.
  name: Email Finder
- description: Verify the deliverability and validity of email addresses with detailed status reporting.
  name: Email Verification
- description: Store, organize, and manage prospect leads with lists, tags, and CRM-like contact management.
  name: Lead Management
- description: Create and manage automated email outreach sequences with recipient tracking and scheduling.
  name: Email Campaigns
- description: Enrich email addresses and domains with personal, company, and firmographic data points.
  name: Data Enrichment
- description: Find companies matching ideal customer profiles using natural language queries and advanced filters.
  name: Company Discovery
finops:
- has_sources: true
  method: derived
  name: Hunter Finops
  primary_unit: email account
  service_category: ''
  slug: hunter-finops
  template: false
image: https://hunter.io/images/hunter-logo.png
integrations:
- description: Push verified leads and enriched contacts directly to Salesforce CRM for pipeline management.
  name: Salesforce
- description: Sync leads and contact data with HubSpot CRM for unified sales and marketing workflows.
  name: HubSpot
- description: Export leads to Pipedrive CRM with enriched contact and company information.
  name: Pipedrive
- description: Connect Hunter with thousands of apps through Zapier for automated lead processing workflows.
  name: Zapier
- description: Export domain search results and verified emails directly to Google Sheets for analysis.
  name: Google Sheets
- description: Integrate lead data with Zoho CRM for end-to-end sales pipeline management.
  name: Zoho CRM
json_schemas:
- name: AccountResult
  property_count: 9
  slug: hunter-account-result
- name: AccountResult
  property_count: 9
  slug: hunter-accountresult
- name: CampaignRecipient
  property_count: 3
  slug: hunter-campaign-recipient
- name: Campaign
  property_count: 9
  slug: hunter-campaign
- name: CampaignRecipient
  property_count: 3
  slug: hunter-campaignrecipient
- name: CompanyEnrichment
  property_count: 30
  slug: hunter-company-enrichment
- name: CompanyGeoLocation
  property_count: 12
  slug: hunter-company-geo-location
- name: CompanyEnrichment
  property_count: 31
  slug: hunter-companyenrichment
- name: CompanyGeoLocation
  property_count: 12
  slug: hunter-companygeolocation
- name: DiscoverRequest
  property_count: 12
  slug: hunter-discover-request
- name: DiscoverResult
  property_count: 3
  slug: hunter-discover-result
- name: DiscoverRequest
  property_count: 12
  slug: hunter-discoverrequest
- name: DiscoverResult
  property_count: 3
  slug: hunter-discoverresult
- name: DomainEmail
  property_count: 12
  slug: hunter-domain-email
- name: DomainSearchResult
  property_count: 7
  slug: hunter-domain-search-result
- name: DomainEmail
  property_count: 13
  slug: hunter-domainemail
- name: DomainSearchResult
  property_count: 7
  slug: hunter-domainsearchresult
- name: EmailCountResult
  property_count: 5
  slug: hunter-email-count-result
- name: EmailFinderResult
  property_count: 11
  slug: hunter-email-finder-result
- name: EmailVerifierResult
  property_count: 14
  slug: hunter-email-verifier-result
- name: EmailCountResult
  property_count: 5
  slug: hunter-emailcountresult
- name: EmailFinderResult
  property_count: 12
  slug: hunter-emailfinderresult
- name: EmailVerifierResult
  property_count: 14
  slug: hunter-emailverifierresult
- name: Error
  property_count: 1
  slug: hunter-error
- name: GeoLocation
  property_count: 7
  slug: hunter-geo-location
- name: GeoLocation
  property_count: 7
  slug: hunter-geolocation
- name: LeadInput
  property_count: 15
  slug: hunter-lead-input
- name: Lead
  property_count: 21
  slug: hunter-lead
- name: LeadInput
  property_count: 15
  slug: hunter-leadinput
- name: LeadsList
  property_count: 4
  slug: hunter-leads-list
- name: LeadsList
  property_count: 4
  slug: hunter-leadslist
- name: Meta
  property_count: 1
  slug: hunter-meta
- name: PaginationMeta
  property_count: 3
  slug: hunter-pagination-meta
- name: PaginationMeta
  property_count: 3
  slug: hunter-paginationmeta
- name: PersonEnrichment
  property_count: 20
  slug: hunter-person-enrichment
- name: PersonEnrichment
  property_count: 21
  slug: hunter-personenrichment
- name: Source
  property_count: 5
  slug: hunter-source
- name: UsageCounter
  property_count: 2
  slug: hunter-usage-counter
- name: UsageCounter
  property_count: 2
  slug: hunter-usagecounter
- name: VerificationStatus
  property_count: 2
  slug: hunter-verification-status
- name: VerificationStatus
  property_count: 2
  slug: hunter-verificationstatus
json_structures:
- name: Hunter Account Result Structure
  property_count: 9
  slug: hunter-account-result-structure
- name: Hunter Campaign Recipient Structure
  property_count: 3
  slug: hunter-campaign-recipient-structure
- name: Hunter Campaign Structure
  property_count: 9
  slug: hunter-campaign-structure
- name: Hunter Company Enrichment Structure
  property_count: 30
  slug: hunter-company-enrichment-structure
- name: Hunter Company Geo Location Structure
  property_count: 12
  slug: hunter-company-geo-location-structure
- name: Hunter Discover Request Structure
  property_count: 12
  slug: hunter-discover-request-structure
- name: Hunter Discover Result Structure
  property_count: 3
  slug: hunter-discover-result-structure
- name: Hunter Domain Email Structure
  property_count: 12
  slug: hunter-domain-email-structure
- name: Hunter Domain Search Result Structure
  property_count: 7
  slug: hunter-domain-search-result-structure
- name: Hunter Email Count Result Structure
  property_count: 5
  slug: hunter-email-count-result-structure
- name: Hunter Email Finder Result Structure
  property_count: 11
  slug: hunter-email-finder-result-structure
- name: Hunter Email Verifier Result Structure
  property_count: 14
  slug: hunter-email-verifier-result-structure
- name: Hunter Error Structure
  property_count: 1
  slug: hunter-error-structure
- name: Hunter Geo Location Structure
  property_count: 7
  slug: hunter-geo-location-structure
- name: Hunter Lead Input Structure
  property_count: 15
  slug: hunter-lead-input-structure
- name: Hunter Lead Structure
  property_count: 21
  slug: hunter-lead-structure
- name: Hunter Leads List Structure
  property_count: 4
  slug: hunter-leads-list-structure
- name: Hunter Meta Structure
  property_count: 1
  slug: hunter-meta-structure
- name: Hunter Pagination Meta Structure
  property_count: 3
  slug: hunter-pagination-meta-structure
- name: Hunter Person Enrichment Structure
  property_count: 20
  slug: hunter-person-enrichment-structure
- name: Hunter Source Structure
  property_count: 5
  slug: hunter-source-structure
- name: Hunter Structure
  property_count: 0
  slug: hunter-structure
- name: Hunter Usage Counter Structure
  property_count: 2
  slug: hunter-usage-counter-structure
- name: Hunter Verification Status Structure
  property_count: 2
  slug: hunter-verification-status-structure
jsonld:
- class_count: 0
  name: Hunter Context
  property_count: 0
  slug: hunter-context
layout: provider
mcp_servers:
- description: Hunter operates a first-party REMOTE MCP server at https://mcp.hunter.io/mcp using the Streamable HTTP transport. It is documented in Hunter's own API reference ("Model Context Protocol (MCP)" section
  name: Hunter Remote MCP Server
  slug: hunter
modified: '2026-08-13'
name: Hunter
nav: Providers
network: true
overview: 'Hunter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account API, Campaigns API, Discover API, and 19 more. Tagged areas include Contact Discovery, Email, Email Verification, Lead Generation, and Prospecting.


  The Hunter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Hunter''s developer surface includes authentication, developer portal, documentation, pricing, engineering blog, signup flow, changelog, and 71 more developer resources.'
plans:
- name: Hunter Plans Pricing
  plan_count: 9
  slug: hunter-plans-pricing
- name: Hunter Price Estimates
  plan_count: 0
  slug: hunter-price-estimates
random_paper: 22
rate_limits:
- limit_count: 15
  name: Hunter Rate Limits
  slug: hunter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hunter — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: hunter-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Hunter API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 8
  slug: hunter-spectral-rules
scopes:
- name: Hunter Scopes
  scope_count: 2
  slug: hunter-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: exemplar
  composite: 76.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 70.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.6
  coverage:
    artifact_dirs: 48
    catalog_earned: 83.4
    catalog_earned_first_party: 24.0
    catalog_gap: 31.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 45.5
    contract_quality: 69.1
    developer_ergonomics: 59.3
    discoverability: 75.0
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hunter/hunter-2026-06-20T182943.png
security:
- kind: authentication
  name: Hunter Authentication
  slug: hunter-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Hunter Domain Security
  slug: hunter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hunter Vulnerability Disclosure
  slug: hunter-vulnerability-disclosure
  summary_line: Hackerone · security.txt
skill_count: 13
skills:
- name: build-sequences
  slug: hunter-build-sequences
  url: https://artifacts.apis.io/hunter/skills/hunter-build-sequences.md
- name: check-usage
  slug: hunter-check-usage
  url: https://artifacts.apis.io/hunter/skills/hunter-check-usage.md
- name: company-enrichment
  slug: hunter-company-enrichment
  url: https://artifacts.apis.io/hunter/skills/hunter-company-enrichment.md
- name: company-lists
  slug: hunter-company-lists
  url: https://artifacts.apis.io/hunter/skills/hunter-company-lists.md
- name: discover
  slug: hunter-discover
  url: https://artifacts.apis.io/hunter/skills/hunter-discover.md
- name: domain-search
  slug: hunter-domain-search
  url: https://artifacts.apis.io/hunter/skills/hunter-domain-search.md
- name: email-finder
  slug: hunter-email-finder
  url: https://artifacts.apis.io/hunter/skills/hunter-email-finder.md
- name: email-verifier
  slug: hunter-email-verifier
  url: https://artifacts.apis.io/hunter/skills/hunter-email-verifier.md
- name: lead-lists
  slug: hunter-lead-lists
  url: https://artifacts.apis.io/hunter/skills/hunter-lead-lists.md
- name: manage-leads
  slug: hunter-manage-leads
  url: https://artifacts.apis.io/hunter/skills/hunter-manage-leads.md
- name: person-enrichment
  slug: hunter-person-enrichment
  url: https://artifacts.apis.io/hunter/skills/hunter-person-enrichment.md
- name: prospecting
  slug: hunter-prospecting
  url: https://artifacts.apis.io/hunter/skills/hunter-prospecting.md
- name: push-to-crm
  slug: hunter-push-to-crm
  url: https://artifacts.apis.io/hunter/skills/hunter-push-to-crm.md
slug: hunter
tags:
- Contact Discovery
- Email
- Email Verification
- Lead Generation
- Prospecting
- Sales Intelligence
use_cases:
- description: Find and verify email addresses for sales outreach by searching company domains and building prospect lists.
  name: Sales Prospecting
- description: Enrich leads with company and personal data to qualify prospects and prioritize outreach efforts.
  name: Lead Qualification
- description: Verify large email lists to reduce bounce rates and improve email deliverability.
  name: Email List Cleaning
- description: Discover key contacts at target accounts using domain search and build targeted outreach campaigns.
  name: Account-Based Marketing
- description: Find professional email addresses for passive candidates at target companies for recruitment campaigns.
  name: Recruitment Outreach
website: https://www.hunter.io/
---
