---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://mention.com/en/pricing/
  - https://en.support.mention.com/en/articles/1904644-api-access-explained
  trial: true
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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: na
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Mention Agentic Access
  operation_count: 36
  slug: mention-agentic-access
  summary_line: 36 operations · 19 acting
api_count: 9
apis:
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  description: The Accounts API from Mention — 5 operations for account CRUD and identity resolution — createAccount, getAccount, updateAccount, deleteAccount and getMe. An access token can only act on its own accou
  name: Mention Accounts API
  phrasing_intents:
  - id: createAccount
    intent: Create a Mention account
    question: How do I sign up a new user for Mention?
  - id: getMe
    intent: Get my own account details
    question: Which account does my access token belong to?
  - id: getAccount
    intent: Fetch another account's details
    question: Can I look up someone else's account details?
  - id: updateAccount
    intent: Update an account
    question: Can I change my own account details?
  - id: deleteAccount
    intent: Delete an account
    question: How do I delete my own account?
  phrasing_ops: 5
  slug: mention-accounts-api
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  description: The Alerts API from Mention — 8 operations for the standing keyword queries Mention crawls the web and social media for — list, create, read, update, pause and unpause an alert, plus the per-account n
  name: Mention Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List an account's media monitoring alerts
    question: Which keyword alerts are set up for my account?
  - id: createAlert
    intent: Create a media monitoring alert
    question: How do I start monitoring a brand name with a new alert?
  - id: getAlert
    intent: Get a media monitoring alert
    question: What query and sources does a specific alert use?
  - id: updateAlert
    intent: Update a media monitoring alert
    question: Can I change the keywords in an existing alert?
  - id: pauseAlert
    intent: Pause a media monitoring alert
    question: How do I stop an alert from collecting new mentions?
  - id: unpauseAlert
    intent: Resume a paused media monitoring alert
    question: How do I turn a paused alert back on?
  - id: getAlertPreferences
    intent: Get an alert's notification preferences
    question: How often does an alert email me?
  - id: updateAlertPreferences
    intent: Update an alert's notification preferences
    question: Can I change how often an alert emails me?
  phrasing_ops: 8
  slug: mention-alerts-api
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  description: The Authors API from Mention — 1 operation. listAuthors returns the authors and influencers behind an alert’s mentions with influence score, reach and the underlying social profile, filterable by kind
  name: Mention Authors API
  phrasing_intents:
  - id: listAuthors
    intent: List authors and influencers behind an alert
    question: Who are the most influential authors behind my alert's mentions?
  phrasing_ops: 1
  slug: mention-authors-api
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  description: The Mentions API from Mention — 6 operations over the results an alert collects — list with an extensive filter surface, read one, read its grouped children, curate folder/tone/tags/read state, mark a
  name: Mention Mentions API
  phrasing_intents:
  - id: listMentions
    intent: List mentions from an alert
    question: How do I pull the latest mentions from a Mention alert?
  - id: getMention
    intent: Get one mention
    question: How do I fetch a single mention by its ID?
  - id: curateMention
    intent: Move or tag a mention
    question: How do I archive or trash a mention?
  - id: getMentionChildren
    intent: List replies under a mention
    question: How do I see replies grouped under a mention?
  - id: markAllMentionsRead
    intent: Mark all mentions as read
    question: How do I mark every mention in an alert as read?
  - id: streamMentions
    intent: Stream new mentions in real time
    question: How do I get new mentions pushed to me as they arrive?
  phrasing_ops: 6
  slug: mention-mentions-api
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  description: 'The Shares API from Mention — 5 operations over the join between an account and an alert. Share is the authorization primitive AND the lifecycle owner of an alert: deleting the last share deletes the '
  name: Mention Shares API
  phrasing_intents:
  - id: listAlertShares
    intent: List shares of an alert
    question: Which accounts is a given alert shared with?
  - id: createAlertShare
    intent: Share an alert with another account
    question: How do I share an alert with a teammate's account?
  - id: getShare
    intent: Get one alert share
    question: Can I look up a single share of an alert?
  - id: updateShare
    intent: Block or unblock an alert share
    question: How do I stop a teammate from accessing an alert?
  - id: deleteShare
    intent: Remove an alert share
    question: How do I revoke someone's access to an alert?
  phrasing_ops: 5
  slug: mention-shares-api
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  description: The Stats API from Mention — 1 operation. getStats returns aggregate counters alert by alert over a date range and interval, with week-day, per-interval tone, country and influencer breakdowns, all ex
  name: Mention Stats API
  phrasing_intents:
  - id: getStats
    intent: Get aggregate alert statistics over a date range
    question: How many mentions did each of my alerts get last month?
  phrasing_ops: 1
  slug: mention-stats-api
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  description: 'The Tags API from Mention — 4 operations for the labels scoped to an alert, including up to five auto-tagging keywords per tag that label incoming mentions automatically. Limits: 100 tags per alert, 2'
  name: Mention Tags API
  phrasing_intents:
  - id: listAlertTags
    intent: List tags on an alert
    question: Which tags are defined on an alert and how many mentions carry each?
  - id: createAlertTag
    intent: Create a tag on an alert
    question: How do I add a new tag to an alert so mentions get auto-tagged?
  - id: renameTag
    intent: Rename or edit an alert tag
    question: Can I rename an existing tag on an alert without losing its mentions?
  - id: deleteTag
    intent: Delete a tag from an alert
    question: How do I remove a tag from an alert?
  phrasing_ops: 4
  slug: mention-tags-api
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  description: 'The Tasks API from Mention — 5 operations for the assignments created on a mention for team mates. assigned_to_account_id is fixed at creation; type, comment and done are updatable. A mention returns '
  name: Mention Tasks API
  phrasing_intents:
  - id: listAlertTasks
    intent: List tasks on an alert
    question: Which tasks have been assigned on an alert?
  - id: createMentionTask
    intent: Assign a mention to a teammate
    question: How do I assign a mention to a teammate?
  - id: getTask
    intent: Get a mention task
    question: What type and comment does a mention task have?
  - id: updateTask
    intent: Mark a mention task done or change its type
    question: How do I mark a mention task as done?
  - id: deleteTask
    intent: Delete a mention task
    question: How do I remove a mention task?
  phrasing_ops: 5
  slug: mention-tasks-api
- baseURL: https://api.mention.net/api
  baseurl_source: declared
  conformant_ops: 1
  description: 'The App API from Mention — 1 operation. GET /app/data returns the reference vocabularies every other Mention endpoint resolves its enumerated values against: alert sources, alert languages and countri'
  name: Mention App API
  phrasing_intents:
  - id: getAppData
    intent: Get app reference data
    question: Which languages, countries and tones can I use for alerts?
  phrasing_ops: 1
  slug: mention-app-api
artifact_total: 32
collections:
- collection_type: open
  name: Mention Accounts API
  slug: open-mention-accounts-api
- collection_type: open
  name: Mention Alerts API
  slug: open-mention-alerts-api
- collection_type: open
  name: Mention App API
  slug: open-mention-app-api
- collection_type: open
  name: Mention Authors API
  slug: open-mention-authors-api
- collection_type: open
  name: Mention Mentions API
  slug: open-mention-mentions-api
- collection_type: open
  name: Mention Shares API
  slug: open-mention-shares-api
- collection_type: open
  name: Mention Stats API
  slug: open-mention-stats-api
- collection_type: open
  name: Mention Tags API
  slug: open-mention-tags-api
- collection_type: open
  name: Mention Tasks API
  slug: open-mention-tasks-api
- collection_type: open
  name: Mention API
  slug: open-mention
common:
- group: other
  href: https://artifacts.apis.io/mention/capabilities/mention-capability-edges.yml
  title: Mention Business Capability Map
  type: CapabilityMap
  url: capabilities/mention-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.mention.com/current/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.mention.com/current/src/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://dev.mention.com/current/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.mention.com/current/src/guidelines/Clients.html
- group: start
  title: ''
  type: Portal
  url: https://mention.com/en/media-monitoring-api/
- group: company
  title: ''
  type: Website
  url: https://mention.com/
- group: operate
  title: ''
  type: Support
  url: https://en.support.mention.com/
- group: company
  title: ''
  type: Blog
  url: https://mention.com/en/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mentionapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mention
- group: commercial
  title: ''
  type: Pricing
  url: https://mention.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://social.agorapulse.com/mention-trial
- group: start
  title: ''
  type: Login
  url: https://web.mention.com/#login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mention.com/en/terms-and-conditions/#general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mention.com/en/terms-and-conditions/#privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://mention.com/en/terms-and-conditions/#security-policy
- group: auth
  title: ''
  type: Compliance
  url: https://mention.com/en/terms-and-conditions/#security-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mention.com/
- group: operate
  href: https://artifacts.apis.io/mention/changelog/mention-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mention-changelog.yml
- group: design
  href: https://artifacts.apis.io/mention/lifecycle/mention-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mention-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mention/conventions/mention-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mention-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mention/authentication/mention-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mention-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mention/scopes/mention-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mention-scopes.yml
- group: design
  href: https://artifacts.apis.io/mention/errors/mention-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mention-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/mention/rate-limits/mention-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mention-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mention/plans/mention-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mention-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/mention/finops/mention-finops.yml
  title: ''
  type: FinOps
  url: finops/mention-finops.yml
- group: design
  href: https://artifacts.apis.io/mention/data-model/mention-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mention-data-model.yml
- group: design
  href: https://artifacts.apis.io/mention/conformance/mention-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mention-conformance.yml
- group: build
  href: https://artifacts.apis.io/mention/packages/mention-packages.yml
  title: ''
  type: Packages
  url: packages/mention-packages.yml
- group: agent
  href: https://artifacts.apis.io/mention/llms/mention-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mention-llms.txt
- group: agent
  href: https://artifacts.apis.io/mention/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mention/agentic-access/mention-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mention-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mention/security/mention-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mention-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mention/security/mention-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mention-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/mention/terms/mention-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mention-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mention/privacy/mention-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mention-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mention/eligibility/mention-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mention-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mention/ai-preferences/mention-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mention-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mention/data-license/mention-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mention-data-license.yml
created: '2026-03-16'
description: Mention is a media monitoring and social listening platform that watches over one billion sources in real time across 42 languages, covering social networks, news, blogs, forums, video and 75+ review sites. Its JSON-based RESTful API, documented at dev.mention.com, gives developers programmatic access to alerts (the standing keyword queries Mention crawls for), the mentions those alerts collect, curation by folder/tone/tag, mention tasks assigned to team mates, alert sharing and permissions, authors and influencer scoring, aggregate statistics, and a long-lived streaming endpoint for real-time delivery. Authentication is a bearer token obtained from a registered app or through an OAuth2 authorization-code flow, and the API version is selected per request with an Accept-Version header. Mention is sold by Agorapulse SAS; API access is a paid add-on rather than an included capability of the published plan.
finops:
- has_sources: true
  method: derived
  name: Mention Finops
  primary_unit: ''
  service_category: ''
  slug: mention-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mention.png
layout: provider
modified: '2026-08-13'
name: Mention
nav: Providers
network: true
overview: 'Mention is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, Alerts API, Authors API, and 6 more. Tagged areas include Alerts, Brand Monitoring, Media Monitoring, Social Listening, and Social Media.


  The Mention catalog on APIs.io includes 1 Spectral governance ruleset.


  Mention''s developer surface includes documentation, API reference, getting-started guide, developer portal, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Mention Plans Pricing
  plan_count: 1
  slug: mention-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Mention Rate Limits
  slug: mention-rate-limits
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Mention API Rules
  rule_count: 78
  severity_counts:
    error: 68
    hint: 0
    info: 2
    warn: 8
  slug: mention-rules
scopes:
- name: Mention Scopes
  scope_count: 0
  slug: mention-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.58
  coverage:
    artifact_dirs: 39
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 58.3
    developer_ergonomics: 57.6
    discoverability: 71.4
    operational_transparency: 61.9
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mention/mention-2026-06-20T185146.png
security:
- kind: authentication
  name: Mention Authentication
  slug: mention-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Mention Domain Security
  slug: mention-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mention Vulnerability Disclosure
  slug: mention-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: mention-monitor-a-brand
  slug: mention-monitor-a-brand
  url: https://artifacts.apis.io/mention/skills/mention-monitor-a-brand.md
- name: mention-share-an-alert-with-a-team
  slug: mention-share-an-alert-with-a-team
  url: https://artifacts.apis.io/mention/skills/mention-share-an-alert-with-a-team.md
- name: mention-stream-and-report
  slug: mention-stream-and-report
  url: https://artifacts.apis.io/mention/skills/mention-stream-and-report.md
- name: mention-triage-and-curate-mentions
  slug: mention-triage-and-curate-mentions
  url: https://artifacts.apis.io/mention/skills/mention-triage-and-curate-mentions.md
slug: mention
tags:
- Alerts
- Brand Monitoring
- Media Monitoring
- Social Listening
- Social Media
- Sentiment Analysis
- Reputation Management
- Influencer Marketing
- Competitive Intelligence
- Streaming
- Marketing
website: https://mention.com/
---
