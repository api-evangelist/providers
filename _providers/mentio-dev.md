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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: mentio-dev Agentic Access
  operation_count: 88
  slug: mentio-dev-agentic-access
  summary_line: 88 operations · 44 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Alerts API from mentio-dev — 11 operation(s) for alerts.
  name: mentio-dev Alerts API
  phrasing_intents:
  - id: getAlert
    intent: Get an alert
    question: How do I see the filter and schedule of one alert?
  - id: updateAlert
    intent: Update an alert
    question: How do I change the filter or schedule of an existing alert?
  - id: deleteAlert
    intent: Delete an alert
    question: How do I stop an alert from running by deleting it?
  - id: listAlerts
    intent: List all alerts
    question: Which alerts am I currently running?
  - id: createAlert
    intent: Create an alert
    question: How do I create a new alert that watches mentions and notifies channels?
  - id: testAlert
    intent: Send a test notification through an alert
    question: How do I check that an alert's channels are working?
  - id: runAlertDigest
    intent: Send an alert's digest now
    question: How do I trigger a digest for an alert right away?
  - id: muteAlertAuthors
    intent: Mute authors on an alert
    question: How do I stop an alert from notifying me about certain authors?
  phrasing_ops: 17
  slug: mentio-dev-alerts-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Analytics API from mentio-dev — 5 operation(s) for analytics.
  name: mentio-dev Analytics API
  phrasing_intents:
  - id: getAnalyticsSummary
    intent: Get headline counts for a window
    question: How many matched and relevant mentions did I get in the last 30 days?
  - id: getAnalyticsSeries
    intent: Chart mentions over time
    question: How have mentions of my keyword trended day by day?
  - id: getAnalyticsBreakdown
    intent: Break mentions down by a dimension
    question: Which platforms mention my keyword most?
  - id: getShareOfVoice
    intent: Compare brand against competitors
    question: How much of the conversation is my brand versus competitors?
  - id: getReviewsReport
    intent: Report review stars per review page
    question: What are the average stars and review counts for my App Store and Google Play pages?
  phrasing_ops: 5
  slug: mentio-dev-analytics-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The API keys API from mentio-dev — 2 operation(s) for api keys.
  name: mentio-dev API keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I mint a new API key for my workspace?
  - id: listApiKeys
    intent: List API keys
    question: Which API keys exist in my workspace?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I revoke an API key that was leaked?
  phrasing_ops: 3
  slug: mentio-dev-api-keys-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Attention API from mentio-dev — 2 operation(s) for attention.
  name: mentio-dev Attention API
  phrasing_intents:
  - id: listAttention
    intent: List attention items
    question: What needs a person's attention right now?
  - id: dismissAttention
    intent: Dismiss an attention item
    question: How do I close an attention item I've dealt with?
  phrasing_ops: 2
  slug: mentio-dev-attention-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Auth API from mentio-dev — 1 operation(s) for auth.
  name: mentio-dev Auth API
  phrasing_intents:
  - id: whoami
    intent: Inspect the current credential
    question: Which workspace does my current API key act on?
  phrasing_ops: 1
  slug: mentio-dev-auth-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Billing API from mentio-dev — 5 operation(s) for billing.
  name: mentio-dev Billing API
  phrasing_intents:
  - id: createTopUp
    intent: Top up the prepaid wallet
    question: How do I add money to my prepaid wallet?
  - id: getWallet
    intent: Check the prepaid wallet balance
    question: What is my current prepaid balance?
  - id: listLedger
    intent: List wallet ledger entries
    question: What has moved money in and out of my wallet?
  - id: listInvoices
    intent: List receipts for top-ups
    question: Where can I see the receipts for my top-ups?
  - id: getInvoiceUrl
    intent: Get a receipt PDF link
    question: Can I download the PDF of a paid receipt?
  phrasing_ops: 5
  slug: mentio-dev-billing-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Company API from mentio-dev — 1 operation(s) for company.
  name: mentio-dev Company API
  phrasing_intents:
  - id: getCompany
    intent: Get the company profile
    question: What name, description and use cases does Mentio know about my company?
  - id: updateCompany
    intent: Update the company profile
    question: How do I change my company's name or description?
  phrasing_ops: 2
  slug: mentio-dev-company-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Feeds API from mentio-dev — 3 operation(s) for feeds.
  name: mentio-dev Feeds API
  phrasing_intents:
  - id: listFeeds
    intent: List RSS and Atom feeds
    question: Which RSS and Atom feeds is my workspace reading?
  - id: createFeed
    intent: Connect an RSS or Atom feed
    question: How do I connect a blog's RSS feed to my workspace?
  - id: importFeeds
    intent: Connect many feeds in one call
    question: Can I add up to 100 feeds in a single request?
  - id: getFeed
    intent: Get a feed
    question: What is the title and status of one feed?
  - id: updateFeed
    intent: Rename a feed or set its sign-in
    question: Can I rename a feed or change its sign-in?
  - id: deleteFeed
    intent: Disconnect a feed
    question: How do I stop my workspace reading a feed?
  phrasing_ops: 6
  slug: mentio-dev-feeds-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Filters API from mentio-dev — 1 operation(s) for filters.
  name: mentio-dev Filters API
  phrasing_intents:
  - id: getFilters
    intent: Get the workspace noise filters
    question: Which terms, authors and repos are excluded from Mentions?
  - id: updateFilters
    intent: Update the workspace noise filters
    question: How do I stop Mentions from storing posts from certain authors?
  phrasing_ops: 2
  slug: mentio-dev-filters-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Groups API from mentio-dev — 2 operation(s) for groups.
  name: mentio-dev Groups API
  phrasing_intents:
  - id: listGroups
    intent: List keyword groups
    question: Which keyword groups exist in my workspace?
  - id: createGroup
    intent: Create a keyword group
    question: How do I group keywords by customer or campaign?
  - id: getGroup
    intent: Get a keyword group
    question: What name and external id does a keyword group have?
  - id: updateGroup
    intent: Rename or re-describe a keyword group
    question: Can I change the name of a keyword group?
  - id: deleteGroup
    intent: Delete a keyword group and its keywords
    question: How do I delete a keyword group and everything in it?
  phrasing_ops: 5
  slug: mentio-dev-groups-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Keywords API from mentio-dev — 4 operation(s) for keywords.
  name: mentio-dev Keywords API
  phrasing_intents:
  - id: createKeyword
    intent: Track a new keyword
    question: How do I start tracking a brand name or competitor term?
  - id: listKeywords
    intent: List keywords with their match stats
    question: Which keywords are tracked in my workspace and how many matches do they have?
  - id: getKeyword
    intent: Get a keyword's settings
    question: What platforms and matching rules does a keyword use?
  - id: updateKeyword
    intent: Update a keyword's settings
    question: Can I mute a keyword without deleting it?
  - id: deleteKeyword
    intent: Delete a keyword
    question: How do I stop tracking a keyword and remove its matches?
  - id: getKeywordHealth
    intent: Check a keyword's match health
    question: Is a keyword earning its cost over the last 30 days?
  - id: duplicateKeyword
    intent: Duplicate a keyword
    question: Can I copy a keyword into another group with the same settings?
  phrasing_ops: 7
  slug: mentio-dev-keywords-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Members API from mentio-dev — 4 operation(s) for members.
  name: mentio-dev Members API
  phrasing_intents:
  - id: listMembers
    intent: List everyone in the workspace
    question: Who are all the members of our workspace?
  - id: listInvitations
    intent: List pending invitations
    question: Which invitations to our workspace are still open?
  - id: createInvitation
    intent: Invite someone to the workspace
    question: How do I invite a teammate to join our workspace?
  - id: revokeInvitation
    intent: Revoke an invitation
    question: How do I cancel an invitation before it is accepted?
  - id: removeMember
    intent: Remove a member from the workspace
    question: How do I remove someone from our workspace?
  phrasing_ops: 5
  slug: mentio-dev-members-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Mentions API from mentio-dev — 5 operation(s) for mentions.
  name: mentio-dev Mentions API
  phrasing_intents:
  - id: updateMention
    intent: Handle or reclassify a mention
    question: How do I mark a mention as ignored or done?
  - id: getMention
    intent: Get one mention
    question: How do I see the full details of a single mention?
  - id: searchMentions
    intent: List mentions matched to keywords
    question: Which mentions match my keywords, and how are they sorted?
  - id: exportMentionsCsv
    intent: Export mentions as CSV
    question: How do I download all my mentions as a CSV file?
  - id: listMentionComments
    intent: List comments under a mention
    question: What comments are under a mention's post?
  - id: exportMentionsJson
    intent: Export mentions as JSON
    question: How do I get all my mentions as a JSON array?
  phrasing_ops: 6
  slug: mentio-dev-mentions-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The People API from mentio-dev — 7 operation(s) for people.
  name: mentio-dev People API
  phrasing_intents:
  - id: exportPeopleCsv
    intent: Export people as CSV
    question: Can I export my people as a CSV file?
  - id: listPeople
    intent: List people
    question: Who are the people mentioned in my keyword groups?
  - id: getPerson
    intent: Get a person
    question: What accounts and reach does one person have?
  - id: updatePerson
    intent: Update a person's annotations
    question: Can I change a person's outreach stage or owner?
  - id: mergePeople
    intent: Merge an account into a person
    question: Can I merge two accounts that belong to the same person?
  - id: splitPerson
    intent: Undo a merged account
    question: Can I undo a merge and make an account its own person again?
  - id: listPersonActivities
    intent: List a person's outreach activities
    question: What has been logged about my contact attempts with a person?
  - id: logPersonActivity
    intent: Log an outreach contact with a person
    question: How do I record that a teammate emailed or called a person?
  phrasing_ops: 9
  slug: mentio-dev-people-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Segments API from mentio-dev — 2 operation(s) for segments.
  name: mentio-dev Segments API
  phrasing_intents:
  - id: listSegments
    intent: List saved segments
    question: Which saved segments do I have?
  - id: createSegment
    intent: Save a segment
    question: How do I save a named filter over my people?
  - id: getSegment
    intent: Get a segment
    question: What filter does a saved segment use?
  - id: updateSegment
    intent: Update a segment
    question: Can I change the filter on a saved segment?
  - id: deleteSegment
    intent: Delete a segment
    question: How do I delete a segment I no longer need?
  phrasing_ops: 5
  slug: mentio-dev-segments-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from mentio-dev — 1 operation(s) for system.
  name: mentio-dev System API
  phrasing_intents:
  - id: getHealth
    intent: Check the system health
    question: Is the Mentio system up and responding?
  phrasing_ops: 1
  slug: mentio-dev-system-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Usage API from mentio-dev — 2 operation(s) for usage.
  name: mentio-dev Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get prepaid balance and usage
    question: How much prepaid balance is left on my Mentio account?
  - id: getUsageBreakdown
    intent: Break down usage by day, platform or keyword
    question: How much has my workspace been charged this month?
  phrasing_ops: 2
  slug: mentio-dev-usage-api
- baseURL: https://api.mentio.dev
  baseurl_source: declared
  description: The Views API from mentio-dev — 2 operation(s) for views.
  name: mentio-dev Views API
  phrasing_intents:
  - id: listViews
    intent: List saved mention views
    question: Which saved views exist in my workspace?
  - id: createView
    intent: Save a named mention filter
    question: How do I save a named filter over mentions?
  - id: getView
    intent: Get a saved mention view
    question: What filter does a saved view apply?
  - id: updateView
    intent: Rename, describe or refilter a view
    question: Can I change the filter of a saved view?
  - id: deleteView
    intent: Delete a saved mention view
    question: How do I remove a saved view?
  phrasing_ops: 5
  slug: mentio-dev-views-api
artifact_total: 59
asyncapis:
- description: ''
  name: Mentio Dev Webhooks
  slug: mentio-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mentio-dev/capabilities/mentio-dev-capability-edges.yml
  title: mentio-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/mentio-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mentio-dev/agentic-access/mentio-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mentio-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mentio-dev/rate-limits/mentio-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mentio-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mentio-dev/plans/mentio-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mentio-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mentio-dev/rules/mentio-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mentio-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mentio-dev/json-ld/mentio-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mentio-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mentio-dev/vocabulary/mentio-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mentio-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mentio-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mentio-dev/asyncapi/mentio-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mentio-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mentio-dev/data-model/mentio-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mentio-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/mentio-dev/cli/mentio-dev-cli.yml
  title: ''
  type: CLI
  url: cli/mentio-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/mentio-dev/conventions/mentio-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mentio-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mentio-dev/authentication/mentio-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mentio-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/mentio-dev/errors/mentio-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mentio-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mentio-dev/conformance/mentio-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mentio-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mentio-dev/llms/mentio-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentio-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/mentio-dev/well-known/mentio-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mentio-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mentio-dev/hosts/mentio-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mentio-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentio-dev/vendors/mentio-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mentio-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentio.dev/terms/
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@mentio-dev/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentio.dev/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://mentio.dev/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mentio-dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mentio.dev/changelog
- group: auth
  href: https://artifacts.apis.io/mentio-dev/security/mentio-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentio-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentio.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mentio.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mentio.dev/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mentio.dev/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://mentio.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://mentio.dev/blog
- group: commercial
  href: https://artifacts.apis.io/mentio-dev/terms/mentio-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mentio-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mentio-dev/privacy/mentio-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mentio-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mentio-dev/eligibility/mentio-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mentio-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mentio-dev/data-license/mentio-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mentio-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mentio-dev/openclaw-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mentio-dev/claude-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mentio-dev/cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mentio.dev/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Mentio provides a social listening API that aggregates data from platforms like Reddit, Hacker News, GitHub, Bluesky, LinkedIn, Stack Overflow, YouTube, TikTok, Instagram, and more. It scores mentions with AI, offers REST endpoints, webhooks, and MCP integration, and includes SDKs for TypeScript and Python. The service targets developers and AI agents needing real‑time brand monitoring and audience insights.
finops:
- has_sources: true
  method: derived
  name: mentio-dev Finops
  primary_unit: ''
  service_category: ''
  slug: mentio-dev-finops
  template: true
image: https://mentio.dev/og.png
json_schemas:
- name: Alert
  property_count: 10
  slug: mentio-dev-alert
- name: AnalyticsBreakdown
  property_count: 3
  slug: mentio-dev-analytics-breakdown
- name: AnalyticsSeries
  property_count: 3
  slug: mentio-dev-analytics-series
- name: AnalyticsSummary
  property_count: 11
  slug: mentio-dev-analytics-summary
- name: AttentionItem
  property_count: 9
  slug: mentio-dev-attention-item
- name: Company
  property_count: 8
  slug: mentio-dev-company
- name: Feed
  property_count: 8
  slug: mentio-dev-feed
- name: FilterGroup
  property_count: 41
  slug: mentio-dev-filter-group
- name: GroupRef
  property_count: 4
  slug: mentio-dev-group-ref
- name: Group
  property_count: 8
  slug: mentio-dev-group
- name: Invitation
  property_count: 6
  slug: mentio-dev-invitation
- name: InvoiceList
  property_count: 1
  slug: mentio-dev-invoice-list
- name: KeywordHealth
  property_count: 11
  slug: mentio-dev-keyword-health
- name: Keyword
  property_count: 20
  slug: mentio-dev-keyword
- name: LedgerList
  property_count: 2
  slug: mentio-dev-ledger-list
- name: Member
  property_count: 6
  slug: mentio-dev-member
- name: Mention
  property_count: 16
  slug: mentio-dev-mention
- name: PersonActivity
  property_count: 7
  slug: mentio-dev-person-activity
- name: Person
  property_count: 12
  slug: mentio-dev-person
- name: ReviewsReport
  property_count: 5
  slug: mentio-dev-reviews-report
- name: Segment
  property_count: 8
  slug: mentio-dev-segment
- name: ShareOfVoice
  property_count: 2
  slug: mentio-dev-share-of-voice
- name: UsageBreakdown
  property_count: 7
  slug: mentio-dev-usage-breakdown
- name: UsageSummary
  property_count: 7
  slug: mentio-dev-usage-summary
- name: View
  property_count: 6
  slug: mentio-dev-view
- name: Wallet
  property_count: 19
  slug: mentio-dev-wallet
- name: Whoami
  property_count: 3
  slug: mentio-dev-whoami
- name: WorkspaceFilters
  property_count: 5
  slug: mentio-dev-workspace-filters
jsonld:
- class_count: 44
  name: Mentio Dev Context
  property_count: 202
  slug: mentio-dev-context
layout: provider
modified: '2026-10-30'
name: mentio-dev
nav: Providers
network: true
overview: 'mentio-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Alerts API, Analytics API, API keys API, and 15 more. Tagged areas include Company, Social Listening, AI Integration, SDK, and Real-Time Monitoring.


  The mentio-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mentio-dev''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, pricing, and 33 more developer resources.'
plans:
- name: mentio-dev Plans Pricing
  plan_count: 3
  slug: mentio-dev-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: mentio-dev Rate Limits
  slug: mentio-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: mentio-dev API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 14
  slug: mentio-dev-rules
score:
  band: strong
  composite: 62.4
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
    base: 62.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.41
  coverage:
    artifact_dirs: 39
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 59.9
    discoverability: 85.7
    operational_transparency: 64.3
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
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
screenshot: https://apis.io/screenshots/mentio-dev/mentio-dev-2026-11-03T135503.png
security:
- kind: authentication
  name: mentio-dev Authentication
  slug: mentio-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mentio-dev Domain Security
  slug: mentio-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: mentio-dev-billing-view-wallet-and-invoices
  slug: mentio-dev-billing-view-wallet-and-invoices
  url: https://artifacts.apis.io/mentio-dev/skills/mentio-dev-billing-view-wallet-and-invoices.md
- name: mentio-dev-create-and-retrieve-group
  slug: mentio-dev-create-and-retrieve-group
  url: https://artifacts.apis.io/mentio-dev/skills/mentio-dev-create-and-retrieve-group.md
- name: mentio-dev-create-test-run-alert
  slug: mentio-dev-create-test-run-alert
  url: https://artifacts.apis.io/mentio-dev/skills/mentio-dev-create-test-run-alert.md
- name: mentio-dev-invite-member
  slug: mentio-dev-invite-member
  url: https://artifacts.apis.io/mentio-dev/skills/mentio-dev-invite-member.md
slug: mentio-dev
tags:
- Company
- Social Listening
- AI Integration
- SDK
- Real-Time Monitoring
website: https://mentio.dev/
---
