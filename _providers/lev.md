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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Lev Agentic Access
  operation_count: 81
  slug: lev-agentic-access
  summary_line: 81 operations · 38 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Account & Team API from Lev — 4 operation(s) for account & team.
  name: Lev Account & Team API
  phrasing_intents:
  - id: getMe
    intent: Get my profile and account details
    question: Which Lev account and platform details belong to the user I'm signed in as?
  - id: getMeAccounts
    intent: List accounts I belong to
    question: On which Lev accounts am I an active member?
  - id: patchMeActiveAccount
    intent: Set my active account
    question: How do I switch which Lev account my user is active on?
  - id: getAccountTeam
    intent: List my account's team members
    question: Who are the team members in my Lev account?
  phrasing_ops: 4
  slug: lev-account-team-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The API Keys API from Lev — 2 operation(s) for api keys.
  name: Lev API Keys API
  phrasing_intents:
  - id: postApiKeys
    intent: Create an API key
    question: How do I generate a new API key?
  - id: getApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: deleteApiKeysKeyId
    intent: Revoke an API key
    question: How do I permanently revoke an API key?
  phrasing_ops: 3
  slug: lev-api-keys-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Billing API from Lev — 2 operation(s) for billing.
  name: Lev Billing API
  phrasing_intents:
  - id: getBillingSummary
    intent: Get subscription metadata and credit balance
    question: What subscription plan is my account on and how much credit do we have?
  - id: getBillingCreditsBalance
    intent: Get the credit balance
    question: How many Lev credits are left on my account?
  phrasing_ops: 2
  slug: lev-billing-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Companies API from Lev — 4 operation(s) for companies.
  name: Lev Companies API
  phrasing_intents:
  - id: getCompanies
    intent: List companies in my account
    question: Which companies are in my Lev account?
  - id: postCompanies
    intent: Create a company
    question: How do I add a new lender or sponsor company to Lev?
  - id: getCompaniesCompanyId
    intent: Get a company
    question: What details are stored for one company?
  - id: patchCompaniesCompanyId
    intent: Update a company
    question: Can I change a company's website or address?
  - id: getCompaniesCompanyIdNotes
    intent: List notes on a company
    question: What notes have been logged on a company?
  - id: postCompaniesCompanyIdNotes
    intent: Add a note to a company
    question: How do I log a note on a company?
  - id: patchCompaniesCompanyIdNotesNoteId
    intent: Edit a company note
    question: Can I edit the text of a note on a company?
  - id: deleteCompaniesCompanyIdNotesNoteId
    intent: Delete a company note
    question: Can I permanently remove a note from a company?
  phrasing_ops: 8
  slug: lev-companies-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Contacts API from Lev — 5 operation(s) for contacts.
  name: Lev Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: Who are the business contacts I store?
  - id: postContacts
    intent: Create a contact
    question: How do I add a lender contact to a company?
  - id: getContactsContactId
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: patchContactsContactId
    intent: Update a contact
    question: How do I change a contact's email or phone numbers?
  - id: postContactsContactIdActionsUnlock
    intent: Reveal an AI-recommended lender contact
    question: How do I reveal a lender contact that Lev's AI recommended?
  - id: getContactsContactIdNotes
    intent: List notes on a contact
    question: How do I read the notes logged on a contact?
  - id: postContactsContactIdNotes
    intent: Add a note to a contact
    question: How do I log a note on a contact?
  - id: patchContactsContactIdNotesNoteId
    intent: Edit a contact note
    question: How do I edit an existing note on a contact?
  phrasing_ops: 9
  slug: lev-contacts-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Deal Financials API from Lev — 1 operation(s) for deal financials.
  name: Lev Deal Financials API
  phrasing_intents:
  - id: getDealsDealIdFinancials
    intent: Get a deal's financial details
    question: What are the financial details of a deal?
  phrasing_ops: 1
  slug: lev-deal-financials-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Deal Properties API from Lev — 1 operation(s) for deal properties.
  name: Lev Deal Properties API
  phrasing_intents:
  - id: getDealsDealIdProperties
    intent: List properties of a deal
    question: Which properties are attached to a deal?
  phrasing_ops: 1
  slug: lev-deal-properties-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Deal Team API from Lev — 1 operation(s) for deal team.
  name: Lev Deal Team API
  phrasing_intents:
  - id: getDealsDealIdTeam
    intent: List team members on a deal
    question: Who is on the team for a given deal?
  phrasing_ops: 1
  slug: lev-deal-team-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Deals API from Lev — 21 operation(s) for deals.
  name: Lev Deals API
  phrasing_intents:
  - id: getDeals
    intent: List deals
    question: Which deals are in my pipeline?
  - id: postDeals
    intent: Create a deal
    question: How do I create a new deal with a requested loan amount?
  - id: getDealsDealId
    intent: Get a deal
    question: What are the details of one deal?
  - id: patchDealsDealId
    intent: Update a deal
    question: Can I change a deal's title or estimated close date?
  - id: deleteDealsDealId
    intent: Archive a deal
    question: How do I archive a deal instead of deleting it?
  - id: postDealsDealIdIndexSearch
    intent: Search a deal's indexed facts
    question: Can I ask a natural-language question about a deal's facts?
  - id: postDealsDealIdIndexObservations
    intent: List candidate values behind a deal fact
    question: Which documents back a fact I found in a deal?
  - id: patchDealsDealIdIndexFacts
    intent: Update a deal fact value
    question: Can I change the value behind a deal fact?
  phrasing_ops: 29
  slug: lev-deals-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Lender Directory API from Lev — 3 operation(s) for lender directory.
  name: Lev Lender Directory API
  phrasing_intents:
  - id: getLendersDirectory
    intent: Browse the lender directory
    question: Which lenders are in the directory?
  - id: getLendersOrgId
    intent: Get a lender's programs
    question: What programs does a particular lender offer?
  - id: getLendersOrgIdPrograms
    intent: List a lender's lending programs
    question: Which lending programs does a lender offer?
  phrasing_ops: 3
  slug: lev-lender-directory-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Lev API Documentation API from Lev — 1 operation(s) for lev api documentation.
  name: Lev API Documentation API
  phrasing_intents:
  - id: getHealth
    intent: Check the API service liveness
    question: Is the Lev API up and responding right now?
  phrasing_ops: 1
  slug: lev-lev-api-documentation-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Market Data API from Lev — 2 operation(s) for market data.
  name: Lev Market Data API
  phrasing_intents:
  - id: getMarketBaseRates
    intent: Get current base rates
    question: What is the current SOFR, CMT and Prime base rate?
  - id: getMarketAssetTypes
    intent: List market asset types
    question: Which asset types can I trade in the market?
  phrasing_ops: 2
  slug: lev-market-data-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Pipelines API from Lev — 3 operation(s) for pipelines.
  name: Lev Pipelines API
  phrasing_intents:
  - id: getPipelines
    intent: List pipelines available to my account
    question: Which pipelines are available to my Lev account?
  - id: getPipelinesPipelineId
    intent: Get a pipeline's status
    question: What statuses are the stages of a pipeline in?
  - id: postDealsDealIdPipeline
    intent: Move a deal to a pipeline stage
    question: How do I move a deal into a pipeline?
  phrasing_ops: 3
  slug: lev-pipelines-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Placements API from Lev — 4 operation(s) for placements.
  name: Lev Placements API
  phrasing_intents:
  - id: getPlacements
    intent: List lender placements
    question: Which lender placements have I created?
  - id: postPlacements
    intent: Create a placement against a deal
    question: How do I record that I reached out to a lender on a deal?
  - id: getPlacementsPlacementId
    intent: Get a placement
    question: What status is a particular placement in?
  - id: patchPlacementsPlacementId
    intent: Update a placement
    question: How do I change the lender status on a placement?
  - id: getPlacementsPlacementIdNotes
    intent: List notes on a placement
    question: What notes have been logged on a placement?
  - id: postPlacementsPlacementIdNotes
    intent: Add a note to a placement
    question: How do I log a note on a lender placement?
  - id: patchPlacementsPlacementIdNotesNoteId
    intent: Edit a placement note
    question: How do I correct a typo in a placement note?
  - id: deletePlacementsPlacementIdNotesNoteId
    intent: Delete a placement note
    question: How do I permanently remove a note from a placement?
  phrasing_ops: 8
  slug: lev-placements-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Quickstart API from Lev — 1 operation(s) for quickstart.
  name: Lev Quickstart API
  phrasing_intents:
  - id: postAuthValidateApiKey
    intent: Validate an API key and get auth details
    question: How do I check that my API key is valid?
  phrasing_ops: 1
  slug: lev-quickstart-api
- baseURL: https://api.lev.com/api/external/v2
  baseurl_source: declared
  description: The Term Sheets API from Lev — 2 operation(s) for term sheets.
  name: Lev Term Sheets API
  phrasing_intents:
  - id: getDealsDealIdTermSheets
    intent: List a deal's term sheets
    question: Which lender term sheets have been sent for a deal?
  - id: postDealsDealIdTermSheets
    intent: Create a term sheet against a placement
    question: How do I send a lender's term sheet for a placement on a deal?
  - id: getDealsDealIdTermSheetsTermSheetId
    intent: Get one term sheet
    question: What are the details of a specific term sheet?
  - id: patchDealsDealIdTermSheetsTermSheetId
    intent: Update a term sheet
    question: Can I change the rate or term on an existing term sheet?
  - id: deleteDealsDealIdTermSheetsTermSheetId
    intent: Delete a term sheet
    question: How do I remove a lender term sheet from a deal?
  phrasing_ops: 5
  slug: lev-term-sheets-api
- baseURL: https://api.lev.com
  baseurl_source: declared
  description: The Index entities API from Lev, for index entities.
  name: Lev Index entities API
  slug: lev-index-api
artifact_total: 94
collections:
- collection_type: postman
  name: Lev Account & Team API
  slug: postman-lev-account-team-api
- collection_type: postman
  name: Lev Account & Team API Keys API
  slug: postman-lev-api-keys-api
- collection_type: postman
  name: Lev Account & Team Billing API
  slug: postman-lev-billing-api
- collection_type: postman
  name: Lev Account & Team Companies API
  slug: postman-lev-companies-api
- collection_type: postman
  name: Lev Account & Team Contacts API
  slug: postman-lev-contacts-api
- collection_type: postman
  name: Lev Account & Team Deal Financials API
  slug: postman-lev-deal-financials-api
- collection_type: postman
  name: Lev Account & Team Deal Properties API
  slug: postman-lev-deal-properties-api
- collection_type: postman
  name: Lev Account & Team Deal Team API
  slug: postman-lev-deal-team-api
- collection_type: postman
  name: Lev Account & Team Deals API
  slug: postman-lev-deals-api
- collection_type: postman
  name: Lev Account & Team Lender Directory API
  slug: postman-lev-lender-directory-api
- collection_type: postman
  name: Lev Account & Team Lev API Documentation API
  slug: postman-lev-lev-api-documentation-api
- collection_type: postman
  name: Lev Account & Team Market Data API
  slug: postman-lev-market-data-api
- collection_type: postman
  name: Lev Account & Team Pipelines API
  slug: postman-lev-pipelines-api
- collection_type: postman
  name: Lev Account & Team Placements API
  slug: postman-lev-placements-api
- collection_type: postman
  name: Lev Account & Team Quickstart API
  slug: postman-lev-quickstart-api
- collection_type: postman
  name: Lev Account & Team Term Sheets API
  slug: postman-lev-term-sheets-api
- collection_type: open
  name: Lev Account & Team API
  slug: open-lev-account-team-api
- collection_type: open
  name: Lev Account & Team API Keys API
  slug: open-lev-api-keys-api
- collection_type: open
  name: Lev Account & Team Billing API
  slug: open-lev-billing-api
- collection_type: open
  name: Lev Account & Team Companies API
  slug: open-lev-companies-api
- collection_type: open
  name: Lev Account & Team Contacts API
  slug: open-lev-contacts-api
- collection_type: open
  name: Lev Account & Team Deal Financials API
  slug: open-lev-deal-financials-api
- collection_type: open
  name: Lev Account & Team Deal Properties API
  slug: open-lev-deal-properties-api
- collection_type: open
  name: Lev Account & Team Deal Team API
  slug: open-lev-deal-team-api
- collection_type: open
  name: Lev Account & Team Deals API
  slug: open-lev-deals-api
- collection_type: open
  name: Lev Account & Team Lender Directory API
  slug: open-lev-lender-directory-api
- collection_type: open
  name: Lev Account & Team Lev API Documentation API
  slug: open-lev-lev-api-documentation-api
- collection_type: open
  name: Lev Account & Team Market Data API
  slug: open-lev-market-data-api
- collection_type: open
  name: Lev Account & Team Pipelines API
  slug: open-lev-pipelines-api
- collection_type: open
  name: Lev Account & Team Placements API
  slug: open-lev-placements-api
- collection_type: open
  name: Lev Account & Team Quickstart API
  slug: open-lev-quickstart-api
- collection_type: open
  name: Lev Account & Team Term Sheets API
  slug: open-lev-term-sheets-api
common:
- group: other
  href: https://artifacts.apis.io/lev/capabilities/lev-capability-edges.yml
  title: Lev Business Capability Map
  type: CapabilityMap
  url: capabilities/lev-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lev/overlays/lev-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lev-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lev/overview
- group: auth
  href: https://artifacts.apis.io/lev/security/lev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lev-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.lev.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lev.com/docs/build/build-on-lev
- group: docs
  title: ''
  type: Documentation
  url: https://www.lev.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.lev.com/docs/build/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lev.com/docs/build/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.lev.com/docs/learn
- group: company
  title: ''
  type: Blog
  url: https://www.lev.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lev.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.lev.com/auth/login?screen_hint=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lev.com/docs/learn/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lev.com/docs/learn/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.lev.com/docs/learn/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.lev.com/docs/learn/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://lev.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.lev.com/docs/changelog
- group: docs
  href: https://artifacts.apis.io/lev/openapi/_original/lev-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/lev-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/lev/llms/lev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lev-llms.txt
- group: agent
  href: https://artifacts.apis.io/lev/mcp/lev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lev/well-known/lev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lev-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lev/authentication/lev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lev/scopes/lev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lev-scopes.yml
- group: design
  href: https://artifacts.apis.io/lev/conventions/lev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lev-conventions.yml
- group: design
  href: https://artifacts.apis.io/lev/conventions/lev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lev-conventions.yml
- group: design
  href: https://artifacts.apis.io/lev/errors/lev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lev-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/lev/rate-limits/lev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lev/plans/lev-plans.yml
  title: ''
  type: Plans
  url: plans/lev-plans.yml
- group: design
  href: https://artifacts.apis.io/lev/lifecycle/lev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lev-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lev/changelog/lev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lev-changelog.yml
- group: build
  href: https://artifacts.apis.io/lev/cli/lev-cli.yml
  title: ''
  type: CLI
  url: cli/lev-cli.yml
- group: build
  href: https://artifacts.apis.io/lev/packages/lev-packages.yml
  title: ''
  type: Packages
  url: packages/lev-packages.yml
- group: design
  href: https://artifacts.apis.io/lev/conformance/lev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lev-conformance.yml
- group: design
  href: https://artifacts.apis.io/lev/data-model/lev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lev/security/lev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lev-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lev/agentic-access/lev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lev-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/lev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/lev/terms/lev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lev/privacy/lev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lev/compliance/lev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lev-compliance.yml
- group: docs
  href: https://artifacts.apis.io/lev/ai-preferences/lev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lev/data-license/lev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lev-data-license.yml
created: '2026-07-17'
description: 'Lev is an AI platform and product system for commercial real estate (CRE) teams, used by sponsors, financing brokers, investment-sales brokers, lenders, capital-markets teams, and enterprise operators. The platform is organized in four layers: CRE apps (CRM, pipeline, vault/data rooms, checklists, memos, commissions), source-backed AI agents (Lev Agent, Lev Memo, Lender Search, Lev Match, Lev Index), CRE data (lender, market, contact, property, and recent-terms data), and a developer platform. That platform layer is the API Evangelist interest: a versioned REST API at api.lev.com covering deals, documents and vaults, checklists, contacts, companies, the lender directory, term sheets, placements, pipelines, market data, account, and billing; a hosted remote MCP server at mcp.lev.com with roughly 60 tools and OAuth 2.1 discovery; and a first-party Python CLI. The API publishes an OpenAPI 3.1 description, scoped API keys, cursor pagination, Idempotency-Key support on writes, request-id
  correlation, and a documented error-type and rate-limit contract.'
finops:
- has_sources: true
  method: derived
  name: Lev Finops
  primary_unit: subscription
  service_category: ''
  slug: lev-finops
  template: false
image: https://www.lev.com/api/og?title=Lev&eyebrow=LEV&accent=commercial+real+estate.
json_schemas:
- name: AccountTeamMember
  property_count: 6
  slug: lev-account-team-member
- name: ApiKey
  property_count: 6
  slug: lev-api-key
- name: BillingSummary
  property_count: 2
  slug: lev-billing-summary
- name: BooleanDeleteResult
  property_count: 1
  slug: lev-boolean-delete-result
- name: ChecklistTask
  property_count: 14
  slug: lev-checklist-task
- name: Company
  property_count: 13
  slug: lev-company
- name: Contact
  property_count: 21
  slug: lev-contact
- name: Credits
  property_count: 3
  slug: lev-credits
- name: CurrentUserResponse
  property_count: 5
  slug: lev-current-user-response
- name: DealDocument
  property_count: 7
  slug: lev-deal-document
- name: DealFinancials
  property_count: 42
  slug: lev-deal-financials
- name: DealIndexEntity
  property_count: 5
  slug: lev-deal-index-entity
- name: DealIndexFactInsertResponse
  property_count: 4
  slug: lev-deal-index-fact-insert-response
- name: DealIndexFact
  property_count: 19
  slug: lev-deal-index-fact
- name: DealIndexObservation
  property_count: 18
  slug: lev-deal-index-observation
- name: DealIndexSearchResult
  property_count: 20
  slug: lev-deal-index-search-result
- name: DealIndexTaxonomyNode
  property_count: 10
  slug: lev-deal-index-taxonomy-node
- name: DealMemoDetail
  property_count: 13
  slug: lev-deal-memo-detail
- name: DealProperty
  property_count: 10
  slug: lev-deal-property
- name: Deal
  property_count: 18
  slug: lev-deal
- name: DealTeamMember
  property_count: 9
  slug: lev-deal-team-member
- name: LenderDirectoryLender
  property_count: 18
  slug: lev-lender-directory-lender
- name: LenderProgram
  property_count: 10
  slug: lev-lender-program
- name: Note
  property_count: 5
  slug: lev-note
- name: PhoneIn
  property_count: 4
  slug: lev-phone-in
- name: Placement
  property_count: 18
  slug: lev-placement
- name: TermSheet
  property_count: 40
  slug: lev-term-sheet
- name: Vault
  property_count: 5
  slug: lev-vault
jsonld:
- class_count: 50
  name: Lev Context
  property_count: 246
  slug: lev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lev.com over HTTP; 60 tools listed.
  name: Lev
  slug: lev
modified: '2026-09-16'
name: Lev
nav: Providers
network: true
overview: 'Lev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account & Team API, API Keys API, Billing API, and 14 more. Tagged areas include Company, Commercial Real Estate, Real Estate, PropTech, and CRE Financing.


  The Lev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lev''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Lev Plans
  plan_count: 4
  slug: lev-plans
- name: Lev Price Estimates
  plan_count: 0
  slug: lev-price-estimates
random_paper: 7
rate_limits:
- limit_count: 6
  name: Lev Rate Limits
  slug: lev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Lev API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 6
  slug: lev-rules
scopes:
- name: Lev Scopes
  scope_count: 11
  slug: lev-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.87
      facet: regulatory
      mean: 20.6
      score: 39.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.76
  coverage:
    artifact_dirs: 47
    catalog_earned: 79.5
    catalog_earned_first_party: 24.0
    catalog_gap: 35.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 84.0
    contract_governance: 18.2
    contract_quality: 71.4
    developer_ergonomics: 68.0
    discoverability: 75.0
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.1
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lev/lev-2026-07-25T224941.png
security:
- kind: authentication
  name: Lev Authentication
  slug: lev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Lev Domain Security
  slug: lev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lev Trust Center
  slug: lev-trust-center
  summary_line: SOC 2 Type II
skill_count: 5
skills:
- name: Create a Lev deal and place it with a lender
  slug: lev-create-deal-and-place
  url: https://artifacts.apis.io/lev/skills/lev-create-deal-and-place.md
- name: Run a Lev deal room and its diligence checklist
  slug: lev-deal-room-documents
  url: https://artifacts.apis.io/lev/skills/lev-deal-room-documents.md
- name: Find lenders for a deal and prepare outreach
  slug: lev-lender-search-and-outreach
  url: https://artifacts.apis.io/lev/skills/lev-lender-search-and-outreach.md
- name: Answer deal questions with source-backed facts
  slug: lev-source-backed-deal-facts
  url: https://artifacts.apis.io/lev/skills/lev-source-backed-deal-facts.md
- name: Sync Lev deals into an external system
  slug: lev-sync-deals
  url: https://artifacts.apis.io/lev/skills/lev-sync-deals.md
slug: lev
tags:
- Company
- Commercial Real Estate
- Real Estate
- PropTech
- CRE Financing
- Lending
- CRM
- Artificial Intelligence
- AI Agents
- Deal Management
- Market Data
- Documents
website: https://www.lev.com/
---
