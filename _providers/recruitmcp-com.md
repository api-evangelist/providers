---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: recruitmcp-com Agentic Access
  operation_count: 85
  slug: recruitmcp-com-agentic-access
  summary_line: 85 operations · 44 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: The workspace and API keys.
  name: recruitmcp-com Account API
  phrasing_intents:
  - id: createWorkspace
    intent: Create a workspace and API key
    question: How do I create a new workspace and get the first API key?
  - id: signupWorkspace
    intent: Sign up a workspace
    question: Is there a signup endpoint that creates a workspace and API key?
  - id: verifyWorkspaceEmail
    intent: Confirm a workspace signup email
    question: How do I confirm the email address I signed up with?
  - id: resendWorkspaceVerification
    intent: Resend a workspace verification email
    question: Can I resend the confirmation email for a workspace?
  - id: requestKeyRecovery
    intent: Request a new API key by email
    question: How do I get a replacement API key if I lost it?
  - id: describeKeyRecovery
    intent: Check a key recovery link
    question: Which workspace does a key recovery link belong to?
  - id: confirmKeyRecovery
    intent: Confirm a key recovery and issue a new key
    question: How do I finish a key recovery and get a new API key?
  - id: getWorkspace
    intent: Get the current workspace and API key
    question: Which workspace am I signed in to and what API key is my current key?
  phrasing_ops: 13
  slug: recruitmcp-com-account-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: Balance, usage, plans, checkout, and auto-refill.
  name: recruitmcp-com Billing API
  phrasing_intents:
  - id: listPlans
    intent: List billing plans and credit rules
    question: Which billing plans and credit rules are available?
  - id: getBalance
    intent: Get the credit balance
    question: How many credits are left on my account?
  - id: getUsage
    intent: Get credit usage
    question: How much have I spent on credits this month?
  - id: createCheckout
    intent: Start a credit pack checkout
    question: How do I buy more credits with a card?
  - id: createSubscription
    intent: Start a subscription checkout
    question: How do I subscribe to a plan?
  - id: changeSubscriptionPlan
    intent: Change the subscription plan
    question: How do I upgrade my subscription plan?
  - id: getAutoRefill
    intent: Get auto-refill settings
    question: Is auto-refill turned on, and what threshold and caps are set?
  - id: updateAutoRefill
    intent: Enable or update auto-refill
    question: How do I turn on auto-refill when my credits run low?
  phrasing_ops: 13
  slug: recruitmcp-com-billing-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: Known companies, and resolving a company name to a URL.
  name: recruitmcp-com Companies API
  phrasing_intents:
  - id: lookupCompanies
    intent: Search known companies
    question: How do I find a company by part of its name?
  - id: resolveCompanies
    intent: Resolve company names to URLs
    question: How do I turn company names into company URLs?
  phrasing_ops: 2
  slug: recruitmcp-com-companies-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: Email and phone for a person, when you ask.
  name: recruitmcp-com Contacts API
  phrasing_intents:
  - id: getPersonContacts
    intent: Get a person's stored contact details
    question: What email and phone does a candidate have stored?
  - id: lookupPersonContacts
    intent: Look up a person's email and phone
    question: Can I get a candidate's email and phone with a confidence score?
  - id: deletePersonContacts
    intent: Delete a person's stored contacts
    question: How do I remove a candidate's stored email and phone?
  - id: lookupContacts
    intent: Look up emails and phones for many people
    question: Can I look up email and phone for up to 100 people at once?
  - id: getContactJob
    intent: Check a contact lookup job
    question: How do I poll a contact lookup that returned 202?
  phrasing_ops: 5
  slug: recruitmcp-com-contacts-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: 'One workspace per end customer: its own seen register, lists, and caps. Credits stay on the account.'
  name: recruitmcp-com Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List sub-workspaces (customers)
    question: Which sub-workspaces have I created?
  - id: createCustomer
    intent: Create a sub-workspace
    question: How do I create a sub-workspace for a client?
  - id: getCustomer
    intent: Get a sub-workspace
    question: What are the details of one customer?
  - id: updateCustomer
    intent: Update a sub-workspace
    question: Can I change a customer's daily credit cap?
  - id: deleteCustomer
    intent: Delete a sub-workspace and its data
    question: How do I delete a customer and its seen register and lists?
  phrasing_ops: 5
  slug: recruitmcp-com-customers-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: Account events and signed webhook endpoints.
  name: recruitmcp-com Events API
  phrasing_intents:
  - id: listEvents
    intent: List account events
    question: What has happened on my account in the last 30 days?
  - id: getEvent
    intent: Get an account event
    question: What happened in a specific event?
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are set up on my account?
  - id: createWebhookEndpoint
    intent: Add a webhook endpoint
    question: How do I get every account event pushed to a URL of my own?
  - id: getWebhookEndpoint
    intent: Get a webhook endpoint
    question: What URL and events does a particular webhook endpoint receive?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop RecruitMCP from posting events to a URL?
  - id: rotateWebhookSecret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  phrasing_ops: 9
  slug: recruitmcp-com-events-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: Saved lists and the seen register.
  name: recruitmcp-com Lists API
  phrasing_intents:
  - id: listSeen
    intent: List people already seen
    question: Which people have I already seen, shortlisted or rejected?
  - id: upsertSeen
    intent: Add or update seen people
    question: How do I add a batch of people to the seen register?
  - id: checkSeen
    intent: Check identities against the seen register
    question: Is a given person already in the seen register?
  - id: getSeenEntry
    intent: Get one seen entry
    question: What status and note are on a specific seen entry?
  - id: updateSeenEntry
    intent: Update a seen entry
    question: Can I change the status or note on a seen entry?
  - id: deleteSeenEntry
    intent: Remove a seen entry
    question: How do I remove a person from the seen register?
  - id: listLists
    intent: List candidate lists
    question: What candidate lists exist in my workspace?
  - id: createList
    intent: Create a candidate list
    question: How do I create a new candidate list?
  phrasing_ops: 15
  slug: recruitmcp-com-lists-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: Erasure, suppression, cache deletion, and the public opt-out.
  name: recruitmcp-com Privacy API
  phrasing_intents:
  - id: createErasure
    intent: Erase a person and suppress them
    question: How do I delete a person's profile and stop them showing up in searches?
  - id: listSuppressions
    intent: List suppression hashes
    question: Which people have been suppressed from search?
  - id: createSuppression
    intent: Suppress a person
    question: How do I block a person from search and contact lookups?
  - id: deleteSuppression
    intent: Lift a suppression
    question: How do I lift a suppression on a person?
  - id: deleteCaches
    intent: Delete cached profiles and contact details
    question: How do I clear cached profiles and contact details?
  - id: requestOptOut
    intent: Request an opt-out
    question: How can someone ask to be removed from every workspace?
  - id: confirmOptOut
    intent: Confirm an opt-out
    question: How do I confirm an opt-out request?
  phrasing_ops: 7
  slug: recruitmcp-com-privacy-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: Cached profiles, live profile fetches, a name and company match, and profile jobs.
  name: recruitmcp-com Profiles API
  phrasing_intents:
  - id: getPerson
    intent: Get a cached person profile
    question: Is a person profile cached in my workspace?
  - id: erasePerson
    intent: Erase a person from the workspace
    question: How do I delete a cached person profile?
  - id: enrichPeople
    intent: Enrich up to 100 profiles
    question: How do I enrich up to 100 people's profiles in one call?
  - id: fetchPeople
    intent: Look up people by IDs or URLs
    question: How do I fetch full profiles for a batch of people by ID?
  - id: matchPerson
    intent: Find a person by name and company
    question: How do I find one person by their name and current company?
  - id: listJobs
    intent: List profile fetch jobs
    question: Which profile fetch jobs are still running?
  - id: getJob
    intent: Poll a profile fetch job
    question: How do I check whether a profile fetch job has finished?
  phrasing_ops: 7
  slug: recruitmcp-com-profiles-api
- baseURL: https://api.recruitmcp.com
  baseurl_source: declared
  description: Search people, and look up places, areas, and filter ids.
  name: recruitmcp-com Search API
  phrasing_intents:
  - id: lookupLocations
    intent: Find geo_ids for a place name
    question: How do I turn a city name into a geo_id for a people search?
  - id: lookupArea
    intent: Find location ids around anchor places
    question: How do I get the location ids within a radius of several anchor cities?
  - id: listIndustries
    intent: List industry ids
    question: What industry ids can I use as filters in a people search?
  - id: listSeniorities
    intent: List seniority level ids
    question: Which seniority level ids are available for filtering people?
  - id: listExperienceRanges
    intent: List experience year ranges
    question: What year buckets exist for total experience and time at current company?
  - id: listFunctions
    intent: List job function ids
    question: What job function ids can I use to filter people?
  - id: listProfileLanguages
    intent: List profile languages
    question: Which languages can I filter people profiles by?
  - id: listCompanyHeadcounts
    intent: List company size ranges
    question: What headcount ranges can I use for a company size filter?
  phrasing_ops: 9
  slug: recruitmcp-com-search-api
artifact_total: 57
asyncapis:
- description: ''
  name: Recruitmcp Com Webhooks
  slug: recruitmcp-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/recruitmcp-com/capabilities/recruitmcp-com-capability-edges.yml
  title: recruitmcp-com Business Capability Map
  type: CapabilityMap
  url: capabilities/recruitmcp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recruitmcp-com/agentic-access/recruitmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recruitmcp-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/recruitmcp-com/rate-limits/recruitmcp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recruitmcp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recruitmcp-com/plans/recruitmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recruitmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/rules/recruitmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/recruitmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/json-ld/recruitmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recruitmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/vocabulary/recruitmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recruitmcp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recruitmcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/asyncapi/recruitmcp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recruitmcp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/data-model/recruitmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recruitmcp-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/recruitmcp-com/changelog/recruitmcp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/recruitmcp-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/conventions/recruitmcp-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/recruitmcp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/conventions/recruitmcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recruitmcp-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://recruitmcp.com/security
- group: auth
  href: https://artifacts.apis.io/recruitmcp-com/authentication/recruitmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recruitmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recruitmcp-com/scopes/recruitmcp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/recruitmcp-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/lifecycle/recruitmcp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recruitmcp-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/errors/recruitmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recruitmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recruitmcp-com/conformance/recruitmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recruitmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recruitmcp-com/llms/recruitmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recruitmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/recruitmcp-com/mcp/recruitmcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recruitmcp-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/recruitmcp-com/well-known/recruitmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recruitmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/recruitmcp-com/hosts/recruitmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recruitmcp-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recruitmcp.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://recruitmcp.com/status
- group: auth
  title: ''
  type: Security
  url: https://recruitmcp.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://recruitmcp.com/console/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recruitmcp.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://recruitmcp.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://recruitmcp.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/recruitmcp-com/security/recruitmcp-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/recruitmcp-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/recruitmcp-com/security/recruitmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recruitmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recruitmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://recruitmcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://recruitmcp.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://recruitmcp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://recruitmcp.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://recruitmcp.com/app
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://recruitmcp.com/openapi.json
  - status: null
    url: https://api.recruitmcp.com/openapi.json
  - status: null
    url: https://mcp.recruitmcp.com/openapi.json
  - status: 401
    url: https://recruitmcp.com/mcp
  - status: 401
    url: https://api.recruitmcp.com/mcp
  - status: 401
    url: https://mcp.recruitmcp.com/mcp
  reason: partner-login
  state: gated
created: '2026-10-31'
description: RecruitMCP provides a recruiting data API and Managed Cloud Platform (MCP) that enables developers and agents to search for people, enrich candidate profiles, and retrieve company and contact information. The service offers searchable candidate data, email and phone enrichment, and integrates with AI assistants. It includes usage credits, preview mode, idempotency guarantees, and detailed error handling. The platform is accessible via a web console and RESTful endpoints, and is positioned as an alternative to traditional recruiting CRMs.
finops:
- has_sources: true
  method: derived
  name: recruitmcp-com Finops
  primary_unit: ''
  service_category: ''
  slug: recruitmcp-com-finops
  template: true
image: https://recruitmcp.com/og?title=RecruitMCP
json_schemas:
- name: AutoRefillInput
  property_count: 4
  slug: recruitmcp-com-auto-refill-input
- name: AutoRefill
  property_count: 9
  slug: recruitmcp-com-auto-refill
- name: Balance
  property_count: 7
  slug: recruitmcp-com-balance
- name: CacheDeletionPreview
  property_count: 7
  slug: recruitmcp-com-cache-deletion-preview
- name: CheckoutSession
  property_count: 4
  slug: recruitmcp-com-checkout-session
- name: CompanyList
  property_count: 5
  slug: recruitmcp-com-company-list
- name: CompanyResolveRequest
  property_count: 4
  slug: recruitmcp-com-company-resolve-request
- name: ContactsLookup
  property_count: 9
  slug: recruitmcp-com-contacts-lookup
- name: Contacts
  property_count: 5
  slug: recruitmcp-com-contacts
- name: CustomerInput
  property_count: 5
  slug: recruitmcp-com-customer-input
- name: CustomerList
  property_count: 4
  slug: recruitmcp-com-customer-list
- name: Customer
  property_count: 9
  slug: recruitmcp-com-customer
- name: DeveloperBilling
  property_count: 14
  slug: recruitmcp-com-developer-billing
- name: Erasure
  property_count: 4
  slug: recruitmcp-com-erasure
- name: EventList
  property_count: 4
  slug: recruitmcp-com-event-list
- name: Event
  property_count: 6
  slug: recruitmcp-com-event
- name: Job
  property_count: 12
  slug: recruitmcp-com-job
- name: ListItemInput
  property_count: 7
  slug: recruitmcp-com-list-item-input
- name: ListItems
  property_count: 4
  slug: recruitmcp-com-list-items
- name: List
  property_count: 7
  slug: recruitmcp-com-list
- name: OptOut
  property_count: 3
  slug: recruitmcp-com-opt-out
- name: PeopleSearchPage
  property_count: 10
  slug: recruitmcp-com-people-search-page
- name: Preview
  property_count: 3
  slug: recruitmcp-com-preview
- name: Profile
  property_count: 17
  slug: recruitmcp-com-profile
- name: SeenEntryInput
  property_count: 8
  slug: recruitmcp-com-seen-entry-input
- name: SeenEntry
  property_count: 10
  slug: recruitmcp-com-seen-entry
- name: SeenList
  property_count: 4
  slug: recruitmcp-com-seen-list
- name: SuppressionList
  property_count: 4
  slug: recruitmcp-com-suppression-list
- name: Usage
  property_count: 7
  slug: recruitmcp-com-usage
- name: WebhookEndpointInput
  property_count: 5
  slug: recruitmcp-com-webhook-endpoint-input
- name: WebhookEndpointList
  property_count: 4
  slug: recruitmcp-com-webhook-endpoint-list
- name: WebhookEndpoint
  property_count: 10
  slug: recruitmcp-com-webhook-endpoint
- name: WebhookTest
  property_count: 4
  slug: recruitmcp-com-webhook-test
- name: Workspace
  property_count: 17
  slug: recruitmcp-com-workspace
jsonld:
- class_count: 66
  name: Recruitmcp Com Context
  property_count: 211
  slug: recruitmcp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at recruitmcp.com.
  name: recruitmcp-com MCP Server
  slug: recruitmcp-com-mcp-yml
modified: '2026-10-31'
name: recruitmcp-com
nav: Providers
network: true
overview: 'recruitmcp-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Billing API, Companies API, and 7 more. Tagged areas include Company, Recruiting, MCP, and Human Resources.


  The recruitmcp-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  recruitmcp-com''s developer surface includes changelog, authentication, sandbox, getting-started guide, documentation, API reference, pricing, and 31 more developer resources.'
plans:
- name: recruitmcp-com Plans Pricing
  plan_count: 1
  slug: recruitmcp-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: recruitmcp-com Rate Limits
  slug: recruitmcp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: recruitmcp-com API Rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 2
    warn: 2
  slug: recruitmcp-com-rules
scopes:
- name: recruitmcp-com Scopes
  scope_count: 1
  slug: recruitmcp-com-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 18.8
      score: 33.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.12
  coverage:
    artifact_dirs: 41
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 40.0
    discoverability: 66.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/recruitmcp-com/recruitmcp-com-2026-11-03T142052.png
security:
- kind: authentication
  name: recruitmcp-com Authentication
  slug: recruitmcp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: recruitmcp-com Domain Security
  slug: recruitmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: recruitmcp-com Trust Center
  slug: recruitmcp-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 1
skills:
- name: workspace
  slug: recruitmcp-com-workspace
  url: https://artifacts.apis.io/recruitmcp-com/skills/recruitmcp-com-workspace.md
slug: recruitmcp-com
tags:
- Company
- Recruiting
- MCP
- Human Resources
website: https://recruitmcp.com/
---
