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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: (Legacy) A visitor's conversations with a bot, in a self-contained shape. Superseded by the Conversations and Messages endpoints, which are recommended for new integrations, and remains fully supporte
  name: Qualified Bot Conversations API
  phrasing_intents:
  - id: listBotConversations
    intent: List legacy bot conversation transcripts
    question: Where can I still pull chatbot conversation transcripts through the older v1 reporting endpoint?
  phrasing_ops: 1
  slug: qualified-com-bot-conversations-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Submit batches of writes for asynchronous processing.
  name: Qualified Bulk API
  phrasing_intents:
  - id: createBulkJob
    intent: Submit a batch of writes as a bulk job
    question: How do I push hundreds of record updates to Qualified in one asynchronous batch?
  - id: getBulkJob
    intent: Check a bulk job's status and results
    question: Has my bulk job finished processing yet?
  phrasing_ops: 2
  slug: qualified-com-bulk-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Cancel a booked meeting by its Salesforce Event ID.
  name: Qualified Cancel Meeting API
  phrasing_intents:
  - id: cancelMeeting
    intent: Cancel a booked meeting
    question: How do I cancel a meeting a prospect booked through Qualified?
  phrasing_ops: 1
  slug: qualified-com-cancel-meeting-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Create and update accounts by domain. Companies cannot be read back.
  name: Qualified Companies API
  phrasing_intents:
  - id: upsertCompany
    intent: Create or update a company by domain
    question: How do I set account-level values like tier or owner for a whole company domain in Qualified?
  - id: listCompanyFields
    intent: List custom company field definitions
    question: Which account-level custom fields can I set on a company?
  phrasing_ops: 2
  slug: qualified-com-companies-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Engaged chat conversations, meaning the visitor exchanged messages with a rep, bot, or AI assistant.
  name: Qualified Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List engaged website conversations
    question: How do I pull every engaged chat conversation that ended last week?
  - id: getConversation
    intent: Get one conversation by id
    question: Can I look up the details of a single chat conversation by its id?
  - id: listConversationMessages
    intent: List the messages in one conversation
    question: How do I read the full transcript of one specific conversation?
  phrasing_ops: 3
  slug: qualified-com-conversations-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Outbound email activity sent from Qualified, with engagement timestamps.
  name: Qualified Emails API
  phrasing_intents:
  - id: listEmails
    intent: List outbound email activity
    question: How do I see which outbound emails were opened, clicked or bounced recently?
  - id: getEmail
    intent: Get one email activity by id
    question: Can I check the status of a single sent email by its id?
  phrasing_ops: 2
  slug: qualified-com-emails-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Submit GDPR deletion requests by email.
  name: Qualified GDPR API
  phrasing_intents:
  - id: createGdprDeletionRequest
    intent: Request GDPR deletion of people by email
    question: How do I erase people's data from Qualified for a GDPR request?
  phrasing_ops: 1
  slug: qualified-com-gdpr-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Create, update, and read lead (person) records and their custom field values.
  name: Qualified Leads API
  phrasing_intents:
  - id: listLeads
    intent: List known leads
    question: How do I pull all leads that are new or changed since yesterday?
  - id: upsertLead
    intent: Create or update a lead by email
    question: How do I add a new lead or update an existing one in Qualified?
  - id: listLeadFields
    intent: List custom lead field definitions
    question: Which person-level custom fields exist on leads?
  - id: getLead
    intent: Get one lead by id
    question: Can I retrieve a single lead's record using its lead id?
  phrasing_ops: 4
  slug: qualified-com-leads-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Meetings offered or booked with a visitor.
  name: Qualified Meetings API
  phrasing_intents:
  - id: listMeetings
    intent: List booked meetings
    question: How do I pull every meeting booked through Qualified last month?
  - id: getMeeting
    intent: Get one meeting by id
    question: Can I read a meeting's latest details in real time by its id?
  phrasing_ops: 2
  slug: qualified-com-meetings-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Individual messages, either across all conversations or within one.
  name: Qualified Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages across all conversations
    question: How do I export every chat message across all conversations for a date range?
  - id: getMessage
    intent: Get one chat message by id
    question: Can I fetch a single chat message by its id?
  phrasing_ops: 2
  slug: qualified-com-messages-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: (Legacy) A visitor's conversations with a human rep, in a self-contained shape. Superseded by the Conversations and Messages endpoints, which are recommended for new integrations, and remains fully su
  name: Qualified Rep Conversations API
  phrasing_intents:
  - id: listRepConversations
    intent: List legacy conversations with human reps
    question: How can I export chats visitors had with a live sales rep from the older v1 endpoint?
  phrasing_ops: 1
  slug: qualified-com-rep-conversations-api
- baseURL: https://api.qualified.com
  baseurl_source: declared
  description: Website sessions, with page views and the conversations and meetings that occurred in them.
  name: Qualified Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List website visitor sessions
    question: How do I list website sessions that ended in a given time window?
  - id: getSession
    intent: Get one website session by id
    question: Can I get the latest data for a single website session by id?
  phrasing_ops: 2
  slug: qualified-com-sessions-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/qualified-com/capabilities/qualified-com-capability-edges.yml
  title: Qualified Business Capability Map
  type: CapabilityMap
  url: capabilities/qualified-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/qualified-com/security/qualified-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualified-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qualified-com/authentication/qualified-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qualified-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.qualified.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.qualified.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://app.qualified.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://app.qualified.com/docs/api
- group: operate
  title: ''
  type: Support
  url: https://university.qualified.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://university.qualified.com/
- group: company
  title: ''
  type: Blog
  url: https://www.qualified.com/plus/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qualified.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.qualified.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qualified.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qualified.com/legal/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.qualified.com/trust
- group: auth
  title: ''
  type: Compliance
  url: https://www.qualified.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qualified.com/
- group: agent
  href: https://artifacts.apis.io/qualified-com/llms/qualified-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qualified-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/qualified-com/scopes/qualified-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/qualified-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/qualified-com/conventions/qualified-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qualified-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/qualified-com/errors/qualified-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qualified-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qualified-com/lifecycle/qualified-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qualified-com-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qualified-com/lifecycle/qualified-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/qualified-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qualified-com/conformance/qualified-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qualified-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/qualified-com/security/qualified-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qualified-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qualified-com/security/qualified-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/qualified-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/qualified-com/data-model/qualified-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qualified-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/qualified-com/overlays/qualified-com-enterprise-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qualified-com-enterprise-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/qualified-com/packages/qualified-com-packages.yml
  title: ''
  type: Packages
  url: packages/qualified-com-packages.yml
- group: design
  href: https://artifacts.apis.io/qualified-com/components/qualified-com-components.yml
  title: ''
  type: Components
  url: components/qualified-com-components.yml
- group: operate
  href: https://artifacts.apis.io/qualified-com/changelog/qualified-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qualified-com-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/qualified-com/plans/qualified-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qualified-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qualified-com/rate-limits/qualified-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qualified-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/qualified-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/qualified-com/terms/qualified-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qualified-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qualified-com/privacy/qualified-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qualified-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qualified-com/compliance/qualified-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qualified-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/qualified-com/eligibility/qualified-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qualified-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qualified-com/ai-preferences/qualified-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qualified-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qualified-com/data-license/qualified-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qualified-com-data-license.yml
created: '2026-08-26'
description: Qualified is a San Francisco based B2B agentic marketing platform built around Piper, an AI SDR agent that engages website visitors in real time with chat, voice, video, email, meeting booking and personalized offers, and works natively alongside Salesforce, HubSpot, Marketo, Eloqua, Outreach, Salesloft, 6sense, Demandbase and Slack. The company publishes the Qualified Enterprise API, a versioned REST contract at api.qualified.com that exposes the underlying records behind the platform — leads, website sessions, conversations, messages, meetings and outbound emails — plus write endpoints for leads and companies, a bulk job endpoint and a GDPR deletion request endpoint, so customers can pipe engagement data into Snowflake, Databricks, BigQuery, Adobe AEP or Eloqua and write enriched records back. The API is bearer-token authenticated with named OAuth-style scopes, cursor paginated, documented for incremental (delta) sync, and is available on the Enterprise and Ultimate plan tiers.
finops:
- has_sources: true
  method: derived
  name: Qualified Finops
  primary_unit: ''
  service_category: ''
  slug: qualified-com-finops
  template: true
image: https://www.qualified.com/favicon.ico
layout: provider
modified: '2026-08-26'
name: Qualified
nav: Providers
network: true
overview: 'Qualified publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Bot Conversations API, Bulk API, Cancel Meeting API, and 9 more. Tagged areas include Company, Conversational Marketing, Sales, Marketing, and Artificial Intelligence.


  The Qualified catalog on APIs.io includes 1 Spectral governance ruleset.


  Qualified''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Qualified Plans Pricing
  plan_count: 3
  slug: qualified-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Qualified Rate Limits
  slug: qualified-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Qualified API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: qualified-com-rules
scopes:
- name: Qualified Scopes
  scope_count: 11
  slug: qualified-com-scopes
  summary_line: 11 scopes
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 60.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.42
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 55.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 73.8
  previous_composite: 67.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/qualified-com/qualified-com-2026-09-02T152601.png
security:
- kind: authentication
  name: Qualified Authentication
  slug: qualified-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qualified Domain Security
  slug: qualified-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Qualified Vulnerability Disclosure
  slug: qualified-com-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Qualified Trust Center
  slug: qualified-com-trust-center
  summary_line: SOC 2 Type II, EU-US Privacy Shield
skill_count: 2
skills:
- name: qualified-com-lead-and-company-writeback
  slug: qualified-com-lead-and-company-writeback
  url: https://artifacts.apis.io/qualified-com/skills/qualified-com-lead-and-company-writeback.md
- name: qualified-com-warehouse-sync
  slug: qualified-com-warehouse-sync
  url: https://artifacts.apis.io/qualified-com/skills/qualified-com-warehouse-sync.md
slug: qualified-com
tags:
- Company
- Conversational Marketing
- Sales
- Marketing
- Artificial Intelligence
- AI Agents
- Lead Generation
- Customer Engagement
- Salesforce
- Analytics
website: https://www.qualified.com/
---
