---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 2
  name: rumoro-dev Agentic Access
  operation_count: 82
  slug: rumoro-dev-agentic-access
  summary_line: 82 operations · 40 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Alerts API from rumoro-dev — 11 operation(s) for alerts.
  name: rumoro-dev Alerts API
  phrasing_intents:
  - id: getAlert
    intent: Get an alert
    question: What filter, schedule and channels does one of my alerts use?
  - id: updateAlert
    intent: Update an alert's filter, schedule or channels
    question: How do I change the filter or schedule of an existing alert?
  - id: deleteAlert
    intent: Delete an alert and its history
    question: How do I stop an alert and remove its delivery history?
  - id: listAlerts
    intent: List my alerts
    question: Which alerts do I have set up?
  - id: createAlert
    intent: Create an alert that posts mentions to channels
    question: How do I get a new alert that posts every matching mention to my Slack channel?
  - id: testAlert
    intent: Send a test message to an alert's channels
    question: Can I send a test message to each channel of an alert right now?
  - id: runAlertDigest
    intent: Send an alert's digest now
    question: How do I send the digest of an alert right away?
  - id: muteAlertAuthors
    intent: Mute authors on an alert
    question: How do I stop an alert from mentioning certain authors?
  phrasing_ops: 17
  slug: rumoro-dev-alerts-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Analytics API from rumoro-dev — 5 operation(s) for analytics.
  name: rumoro-dev Analytics API
  phrasing_intents:
  - id: getAnalyticsSummary
    intent: Get summary counts for keywords
    question: How many mentions and people are talking about my keywords this week?
  - id: getAnalyticsSeries
    intent: Chart keyword mentions over time
    question: How have mentions of my keywords trended day by day?
  - id: getAnalyticsBreakdown
    intent: Break down mentions by row
    question: Which platform has the most mentions of my keywords?
  - id: getShareOfVoice
    intent: Compare keyword share of voice
    question: What share of voice do my keywords have versus competitors?
  - id: getReviewsReport
    intent: Get review stats from app stores and maps
    question: How many reviews have my keywords collected on Google Play and the App Store?
  phrasing_ops: 5
  slug: rumoro-dev-analytics-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The API keys API from rumoro-dev — 2 operation(s) for api keys.
  name: rumoro-dev API keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I issue a new API key for a script or contractor?
  - id: listApiKeys
    intent: List active API keys
    question: Which API keys are currently active in my workspace?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I immediately disable an API key that leaked?
  phrasing_ops: 3
  slug: rumoro-dev-api-keys-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Attention API from rumoro-dev — 2 operation(s) for attention.
  name: rumoro-dev Attention API
  phrasing_intents:
  - id: listAttention
    intent: List items that need a person
    question: Which keywords spiked in mentions or sentiment recently?
  - id: dismissAttention
    intent: Dismiss an attention item
    question: How do I dismiss an attention item so it stops showing?
  phrasing_ops: 2
  slug: rumoro-dev-attention-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Auth API from rumoro-dev — 1 operation(s) for auth.
  name: rumoro-dev Auth API
  phrasing_intents:
  - id: whoami
    intent: Check which workspace and type my credential has
    question: Which workspace does my current credential belong to?
  phrasing_ops: 1
  slug: rumoro-dev-auth-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Billing API from rumoro-dev — 5 operation(s) for billing.
  name: rumoro-dev Billing API
  phrasing_intents:
  - id: createTopUp
    intent: Start a top-up
    question: How do I add money to my balance?
  - id: getWallet
    intent: Get the prepaid balance
    question: How much money is left in my balance?
  - id: listLedger
    intent: List balance ledger entries
    question: What has been debited from my balance?
  - id: listInvoices
    intent: List top-up receipts
    question: Where are my top-up receipts?
  - id: getInvoiceUrl
    intent: Get a receipt PDF link
    question: Can I download a receipt for a paid order?
  phrasing_ops: 5
  slug: rumoro-dev-billing-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Company API from rumoro-dev — 1 operation(s) for company.
  name: rumoro-dev Company API
  phrasing_intents:
  - id: getCompany
    intent: Get my company profile
    question: What does the classifier know about my company?
  - id: updateCompany
    intent: Update my company profile
    question: How do I change our company description or use cases?
  phrasing_ops: 2
  slug: rumoro-dev-company-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Filters API from rumoro-dev — 1 operation(s) for filters.
  name: rumoro-dev Filters API
  phrasing_intents:
  - id: getFilters
    intent: Get the workspace noise filters
    question: Which terms, authors and repos are excluded from my workspace?
  - id: updateFilters
    intent: Update the workspace noise filters
    question: How do I stop Rumoro from storing mentions of a term or author?
  phrasing_ops: 2
  slug: rumoro-dev-filters-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Groups API from rumoro-dev — 2 operation(s) for groups.
  name: rumoro-dev Groups API
  phrasing_intents:
  - id: listGroups
    intent: List keyword groups
    question: Which keyword groups exist in my workspace?
  - id: createGroup
    intent: Create a keyword group
    question: How do I group keywords by client or campaign?
  - id: getGroup
    intent: Get a keyword group
    question: How many keywords are in a given group?
  - id: updateGroup
    intent: Rename or relabel a keyword group
    question: Can I change a group's name or external id?
  - id: deleteGroup
    intent: Delete a keyword group
    question: Can I delete a group and all its keywords?
  phrasing_ops: 5
  slug: rumoro-dev-groups-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Keywords API from rumoro-dev — 4 operation(s) for keywords.
  name: rumoro-dev Keywords API
  phrasing_intents:
  - id: createKeyword
    intent: Start monitoring a word or phrase
    question: How do I start monitoring a brand name for mentions?
  - id: listKeywords
    intent: List keywords and their match counts
    question: Which keywords are set up in my workspace and how many matches have they earned?
  - id: getKeyword
    intent: Get a keyword's settings and cost
    question: What platforms is a particular keyword polling, and how much has it cost this month?
  - id: updateKeyword
    intent: Rename, mute or change a keyword
    question: Can I rename a keyword without losing its past mentions?
  - id: deleteKeyword
    intent: Delete a keyword and its matches
    question: How do I stop monitoring a keyword and remove its matches?
  - id: duplicateKeyword
    intent: Copy a keyword with a new term
    question: Can I make a copy of a keyword under a different term?
  - id: getKeywordHealth
    intent: Check a keyword's health over a time range
    question: Is a keyword earning its cost over the last 30 days?
  phrasing_ops: 7
  slug: rumoro-dev-keywords-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Members API from rumoro-dev — 4 operation(s) for members.
  name: rumoro-dev Members API
  phrasing_intents:
  - id: listMembers
    intent: List workspace members
    question: Who are the members of my workspace?
  - id: listInvitations
    intent: List pending member invitations
    question: Which invitations to my workspace are still pending?
  - id: createInvitation
    intent: Invite a member by email
    question: How do I invite someone to join my workspace?
  - id: revokeInvitation
    intent: Revoke a pending invitation
    question: Can I cancel an invitation before it is accepted?
  - id: removeMember
    intent: Remove a workspace member
    question: How do I remove someone from my workspace?
  phrasing_ops: 5
  slug: rumoro-dev-members-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Mentions API from rumoro-dev — 5 operation(s) for mentions.
  name: rumoro-dev Mentions API
  phrasing_intents:
  - id: updateMention
    intent: Handle or reclassify a mention
    question: How do I mark a mention as handled or ignored?
  - id: getMention
    intent: Get one mention
    question: How do I fetch a single mention by its id?
  - id: listMentionComments
    intent: List comments on a mention
    question: What comments have been posted on a mention's original post?
  - id: searchMentions
    intent: List mentions
    question: Which mentions are relevant to a given keyword?
  - id: exportMentionsCsv
    intent: Export mentions as CSV
    question: How do I download mentions as a CSV file?
  - id: exportMentionsJson
    intent: Export mentions as JSON
    question: Can I get all mentions back in one JSON response?
  phrasing_ops: 6
  slug: rumoro-dev-mentions-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The People API from rumoro-dev — 7 operation(s) for people.
  name: rumoro-dev People API
  phrasing_intents:
  - id: exportPeopleCsv
    intent: Export people as CSV
    question: Can I download all the people I'm listening to as a CSV file?
  - id: listPeople
    intent: List people I'm listening to
    question: Who are the people I'm listening to across my social accounts?
  - id: getPerson
    intent: Get one person's profile
    question: What accounts and stats does one person have in my workspace?
  - id: updatePerson
    intent: Update a person's tags, notes or owner
    question: How do I change a person's outreach stage or owner?
  - id: mergePeople
    intent: Merge two people into one
    question: How do I merge two accounts that belong to the same person?
  - id: splitPerson
    intent: Undo a person merge
    question: Can I reverse a merge so an account becomes its own person again?
  - id: listPersonActivities
    intent: List a person's outreach activities
    question: What have I and my team logged about a person across all their accounts?
  - id: logPersonActivity
    intent: Log a contact with a person
    question: How do I log an email or call with a person I'm listening to?
  phrasing_ops: 9
  slug: rumoro-dev-people-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Segments API from rumoro-dev — 2 operation(s) for segments.
  name: rumoro-dev Segments API
  phrasing_intents:
  - id: listSegments
    intent: List saved segments
    question: Which saved segments do I have and how many people are in each?
  - id: createSegment
    intent: Save a people filter as a segment
    question: How do I save a people filter so I can reuse it later?
  - id: getSegment
    intent: Get a segment's filter and count
    question: What filter does a saved segment use, and how many people match it right now?
  - id: updateSegment
    intent: Rename, describe or replace a segment's filter
    question: Can I change the filter a segment uses?
  - id: deleteSegment
    intent: Delete a segment
    question: How do I delete a segment I no longer need?
  phrasing_ops: 5
  slug: rumoro-dev-segments-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from rumoro-dev — 1 operation(s) for system.
  name: rumoro-dev System API
  phrasing_intents:
  - id: getHealth
    intent: Check the API is up
    question: Is the Rumoro API up right now?
  phrasing_ops: 1
  slug: rumoro-dev-system-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Usage API from rumoro-dev — 2 operation(s) for usage.
  name: rumoro-dev Usage API
  phrasing_intents:
  - id: getUsage
    intent: Check tracking status and balance
    question: Is tracking stopped or my balance low?
  - id: getUsageBreakdown
    intent: Break down usage charges
    question: How much did each keyword cost me this month?
  phrasing_ops: 2
  slug: rumoro-dev-usage-api
- baseURL: https://api.rumoro.dev
  baseurl_source: declared
  description: The Views API from rumoro-dev — 2 operation(s) for views.
  name: rumoro-dev Views API
  phrasing_intents:
  - id: listViews
    intent: List saved mention views
    question: Which saved views exist in my workspace?
  - id: createView
    intent: Save a named mention filter as a view
    question: How do I save a mention filter under a name?
  - id: getView
    intent: Get a saved view's filter
    question: What filter does a saved view use?
  - id: updateView
    intent: Rename or change a saved view
    question: Can I change the filter of a saved view?
  - id: deleteView
    intent: Delete a saved view
    question: How do I delete a saved view?
  phrasing_ops: 5
  slug: rumoro-dev-views-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/rumoro-dev/capabilities/rumoro-dev-capability-edges.yml
  title: rumoro-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/rumoro-dev-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/rumoro-dev/well-known/rumoro-dev-modelcontextprotocol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rumoro-dev-modelcontextprotocol-security.txt
- group: agent
  href: https://artifacts.apis.io/rumoro-dev/agentic-access/rumoro-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rumoro-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rumoro-dev/rate-limits/rumoro-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rumoro-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rumoro-dev/rules/rumoro-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/rumoro-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/rumoro-dev/json-ld/rumoro-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rumoro-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/rumoro-dev/vocabulary/rumoro-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rumoro-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rumoro-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rumoro-dev/data-model/rumoro-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rumoro-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/rumoro-dev/cli/rumoro-dev-cli.yml
  title: ''
  type: CLI
  url: cli/rumoro-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/rumoro-dev/changelog/rumoro-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rumoro-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/rumoro-dev/conventions/rumoro-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rumoro-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rumoro-dev/authentication/rumoro-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rumoro-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rumoro-dev/scopes/rumoro-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rumoro-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/rumoro-dev/errors/rumoro-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rumoro-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rumoro-dev/conformance/rumoro-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rumoro-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rumoro-dev/llms/rumoro-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rumoro-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/rumoro-dev/mcp/rumoro-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rumoro-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rumoro-dev/well-known/rumoro-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rumoro-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/rumoro-dev/hosts/rumoro-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rumoro-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/rumoro-dev/vendors/rumoro-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rumoro-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/rumoro-dev/packages/rumoro-dev-packages.yml
  title: ''
  type: Packages
  url: packages/rumoro-dev-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@rumoro-dev/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://rumoro.dev/news
- group: start
  title: ''
  type: Login
  url: https://app.rumoro.dev/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.rumoro.dev/changelog
- group: auth
  href: https://artifacts.apis.io/rumoro-dev/security/rumoro-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rumoro-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rumoro.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rumoro.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://rumoro.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://app.rumoro.dev/login?mode=signup
- group: operate
  title: ''
  type: Support
  url: mailto:markus@rumoro.dev
- group: company
  title: ''
  type: Blog
  url: https://rumoro.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rumoro.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rumoro.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rumoro.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/rumoro-dev/terms/rumoro-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rumoro-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rumoro-dev/privacy/rumoro-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rumoro-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rumoro-dev/eligibility/rumoro-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rumoro-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rumoro-dev/ai-preferences/rumoro-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rumoro-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rumoro-dev/data-license/rumoro-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rumoro-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://rumoro.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://app.rumoro.dev/.well-known/agent-skills/index.json
created: '2026-10-31'
description: Rumoro provides an agent‑first social listening tool and API that monitors 16 major platforms—including Reddit, X, Hacker News, GitHub, Bluesky, LinkedIn, TikTok, Instagram, Stack Overflow, DEV, YouTube, News sites, App Store, Google Play, Trustpilot, and Google reviews—to deliver relevant mentions to Slack, webhooks, or AI agents. It offers a free starter credit, transparent pricing per keyword, and real‑time relevance scoring, enabling brands to stay informed and act on conversations that matter.
image: https://rumoro.dev/rumoro-logo-black.png
json_schemas:
- name: Alert
  property_count: 10
  slug: rumoro-dev-alert
- name: AnalyticsBreakdown
  property_count: 3
  slug: rumoro-dev-analytics-breakdown
- name: AnalyticsSeries
  property_count: 3
  slug: rumoro-dev-analytics-series
- name: AnalyticsSummary
  property_count: 11
  slug: rumoro-dev-analytics-summary
- name: AttentionItem
  property_count: 9
  slug: rumoro-dev-attention-item
- name: Company
  property_count: 8
  slug: rumoro-dev-company
- name: FilterGroup
  property_count: 36
  slug: rumoro-dev-filter-group
- name: GroupRef
  property_count: 4
  slug: rumoro-dev-group-ref
- name: Group
  property_count: 8
  slug: rumoro-dev-group
- name: Invitation
  property_count: 6
  slug: rumoro-dev-invitation
- name: InvoiceList
  property_count: 1
  slug: rumoro-dev-invoice-list
- name: KeywordHealth
  property_count: 11
  slug: rumoro-dev-keyword-health
- name: Keyword
  property_count: 18
  slug: rumoro-dev-keyword
- name: LedgerList
  property_count: 2
  slug: rumoro-dev-ledger-list
- name: Member
  property_count: 6
  slug: rumoro-dev-member
- name: Mention
  property_count: 14
  slug: rumoro-dev-mention
- name: PersonActivity
  property_count: 7
  slug: rumoro-dev-person-activity
- name: Person
  property_count: 12
  slug: rumoro-dev-person
- name: ReviewsReport
  property_count: 5
  slug: rumoro-dev-reviews-report
- name: Segment
  property_count: 7
  slug: rumoro-dev-segment
- name: ShareOfVoice
  property_count: 2
  slug: rumoro-dev-share-of-voice
- name: UsageBreakdown
  property_count: 6
  slug: rumoro-dev-usage-breakdown
- name: UsageSummary
  property_count: 7
  slug: rumoro-dev-usage-summary
- name: View
  property_count: 6
  slug: rumoro-dev-view
- name: Wallet
  property_count: 19
  slug: rumoro-dev-wallet
- name: Whoami
  property_count: 3
  slug: rumoro-dev-whoami
- name: WorkspaceFilters
  property_count: 5
  slug: rumoro-dev-workspace-filters
jsonld:
- class_count: 42
  name: Rumoro Dev Context
  property_count: 186
  slug: rumoro-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.rumoro.dev.
  name: rumoro-dev MCP Server
  slug: rumoro-dev-mcp-yml
modified: '2026-10-31'
name: rumoro-dev
nav: Providers
network: true
overview: 'rumoro-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Alerts API, Analytics API, API keys API, and 14 more. Tagged areas include Social Listening, Artificial Intelligence, Monitoring, and Analytics.


  The rumoro-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  rumoro-dev''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 36 more developer resources.'
plans:
- name: rumoro-dev Plans Pricing
  plan_count: 0
  slug: rumoro-dev-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 9
  name: rumoro-dev Rate Limits
  slug: rumoro-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: rumoro-dev API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 15
  slug: rumoro-dev-rules
scopes:
- name: rumoro-dev Scopes
  scope_count: 2
  slug: rumoro-dev-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.19
  coverage:
    artifact_dirs: 44
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 64.5
    discoverability: 78.3
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rumoro-dev/rumoro-dev-2026-11-03T142526.png
security:
- kind: authentication
  name: rumoro-dev Authentication
  slug: rumoro-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: rumoro-dev Domain Security
  slug: rumoro-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: keyword-management
  slug: rumoro-dev-keyword-management
  url: https://artifacts.apis.io/rumoro-dev/skills/rumoro-dev-keyword-management.md
slug: rumoro-dev
tags:
- Social Listening
- Artificial Intelligence
- Monitoring
- Analytics
website: https://rumoro.dev/
---
