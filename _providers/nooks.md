---
access_model:
  confidence: medium
  label: Public API, sales-gated pricing
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://developer.nooks.in/
  - https://www.nooks.ai/pricing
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Nooks Agentic Access
  operation_count: 74
  slug: nooks-agentic-access
  summary_line: 74 operations · 26 acting
api_count: 1
apis:
- description: Nooks operates a hosted, remote Model Context Protocol server at https://mcp.nooks.in/. It is OAuth-protected — an anonymous `tools/list` returns HTTP 401 `invalid_token` — and publishes RFC 9728 prot
  name: Nooks MCP Server
  slug: nooks-mcp-server
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Access account (company) records
  name: Nooks Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts in the workspace
    question: Which companies are in my Nooks workspace?
  - id: getAccount
    intent: Get an account by ID
    question: How do I look up one account by its ID?
  phrasing_ops: 2
  slug: nooks-accounts-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Access call records
  name: Nooks Calls API
  phrasing_intents:
  - id: listCalls
    intent: List calls made on the SEP
    question: Which calls were made on the Nooks SEP?
  - id: getCall
    intent: Get a call by ID
    question: What happened on a specific call?
  phrasing_ops: 2
  slug: nooks-calls-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Access email records
  name: Nooks Emails API
  phrasing_intents:
  - id: listEmails
    intent: List sent sequence emails
    question: Which emails were sent to a particular prospect?
  - id: getEmail
    intent: Get a sent sequence email
    question: How do I look up one sent email by ID?
  phrasing_ops: 2
  slug: nooks-emails-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Inspect the authenticated principal
  name: Nooks Introspection API
  phrasing_intents:
  - id: getMe
    intent: Check my current credential
    question: Is my current API key still valid?
  phrasing_ops: 1
  slug: nooks-introspection-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Manage mailboxes (email aliases)
  name: Nooks Mailboxes API
  phrasing_intents:
  - id: listMailboxes
    intent: List email aliases (mailboxes)
    question: Which email aliases does a user have set up?
  - id: getMailbox
    intent: Get an email alias
    question: What are the details of one mailbox?
  phrasing_ops: 2
  slug: nooks-mailboxes-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: The Nooks Sequencing API API from Nooks — 0 operation(s) for nooks sequencing api.
  name: Nooks Sequencing API
  slug: nooks-nooks-sequencing-api-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Create CRM notes on prospects and accounts
  name: Nooks Notes API
  phrasing_intents:
  - id: createProspectNote
    intent: Add a CRM note to a prospect
    question: How do I write a note on a prospect that came from Salesforce or HubSpot?
  - id: createAccountNote
    intent: Add a CRM note to an account
    question: Can I leave a note on an account that syncs with Salesforce or HubSpot?
  phrasing_ops: 2
  slug: nooks-notes-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Manage prospects
  name: Nooks Prospects API
  phrasing_intents:
  - id: listProspects
    intent: List prospects enrolled in a sequence
    question: Which prospects are enrolled in a particular sequence?
  - id: syncProspects
    intent: Sync CRM records into Nooks prospects
    question: How do I import Salesforce or HubSpot contacts into Nooks as prospects?
  - id: getProspect
    intent: Get a prospect by ID
    question: How do I look up one prospect by its ID?
  phrasing_ops: 3
  slug: nooks-prospects-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Manage sales sequences
  name: Nooks Sequences API
  phrasing_intents:
  - id: listSequences
    intent: List sequences
    question: Which sequences do I have in Nooks?
  - id: createSequence
    intent: Create a sequence
    question: How do I create a new sequence?
  - id: getSequence
    intent: Get a sequence
    question: What is the name and type of a sequence?
  - id: updateSequence
    intent: Enable or disable a sequence
    question: How do I pause a sequence?
  phrasing_ops: 4
  slug: nooks-sequences-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Access sequence step definitions
  name: Nooks Sequence Steps API
  phrasing_intents:
  - id: listSequenceSteps
    intent: List sequence steps
    question: Which steps make up a sequence?
  - id: getSequenceStep
    intent: Get a sequence step
    question: How do I look up one sequence step by ID?
  phrasing_ops: 2
  slug: nooks-sequencesteps-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Manage tasks (one-off calls and email activities)
  name: Nooks Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List outreach tasks
    question: Which calls and emails have been assigned to my reps?
  - id: createTask
    intent: Create a one-off task
    question: How do I add a call or follow-up task to a prospect?
  - id: getTask
    intent: Get a task
    question: What are the details of one task?
  - id: updateTask
    intent: Edit an existing task
    question: Can I reschedule a task I already created?
  - id: deleteTask
    intent: Delete a task
    question: What happens to the sequence when I delete a task?
  - id: completeTask
    intent: Mark a task as completed
    question: What happens to the next task in the sequence when I complete one?
  - id: skipTask
    intent: Skip a task without completing it
    question: How do I skip contact tasks in a sequence without doing the action?
  phrasing_ops: 7
  slug: nooks-tasks-api
- baseURL: https://partner-api.nooks.in/v1
  baseurl_source: declared
  description: Manage workspace users
  name: Nooks Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the workspace
    question: Which users have active seats in my workspace?
  - id: getUser
    intent: Get a user by ID
    question: How do I fetch one user's details from their ID?
  phrasing_ops: 2
  slug: nooks-users-api
- baseURL: https://mcp.nooks.in/
  baseurl_source: declared
  description: Access call disposition definitions
  name: Nooks Call Dispositions API
  phrasing_intents:
  - id: listCallDispositions
    intent: List call dispositions
    question: Which call dispositions are available in my workspace?
  - id: getCallDisposition
    intent: Get a call disposition
    question: How do I look up one call disposition by ID?
  phrasing_ops: 2
  slug: nooks-call-dispositions-api
- baseURL: https://mcp.nooks.in/
  baseurl_source: declared
  description: Access email template content
  name: Nooks Email Templates API
  phrasing_intents:
  - id: getEmailTemplate
    intent: Get an email template
    question: How do I fetch the full content of an email template by its ID?
  phrasing_ops: 1
  slug: nooks-email-templates-api
- baseURL: https://mcp.nooks.in/
  baseurl_source: declared
  description: Track prospect enrollments in sequences
  name: Nooks Sequence States API
  phrasing_intents:
  - id: listSequenceStates
    intent: List sequence enrollments
    question: Which prospects are enrolled in a sequence?
  - id: createSequenceState
    intent: Enroll a prospect in a sequence
    question: How do I enroll a prospect into a Nooks sequence?
  - id: getSequenceState
    intent: Get a sequence enrollment
    question: What state is a prospect in within a sequence?
  - id: deleteSequenceState
    intent: Remove a prospect from a sequence
    question: How do I unenroll a prospect from a sequence?
  - id: finishSequenceState
    intent: Mark a sequence state as finished
    question: How do I mark a prospect's sequence as complete?
  phrasing_ops: 5
  slug: nooks-sequence-states-api
artifact_total: 31
asyncapis:
- description: ''
  name: Nooks Webhooks
  slug: nooks-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/nooks/rate-limits/nooks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nooks-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/nooks/capabilities/nooks-capability-edges.yml
  title: Nooks Business Capability Map
  type: CapabilityMap
  url: capabilities/nooks-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nooks/overlays/nooks-sequencing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nooks-sequencing-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.nooks.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nooks.in/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nooks.in/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.nooks.in/
- group: operate
  title: ''
  type: Support
  url: https://nooks.help.usepylon.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://nooks.help.usepylon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NooksApp
- group: start
  title: ''
  type: Login
  url: https://app.nooks.in
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nooks.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.nooks.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nooks.ai/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nooks.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nooks.in/
- group: auth
  href: https://artifacts.apis.io/nooks/security/nooks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nooks-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.nooks.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.nooks.ai/responsible-disclosure-process
- group: auth
  href: https://artifacts.apis.io/nooks/security/nooks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nooks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nooks/security/nooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nooks-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nooks/well-known/nooks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nooks-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nooks/llms/nooks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nooks-llms.txt
- group: build
  href: https://artifacts.apis.io/nooks/packages/nooks-packages.yml
  title: ''
  type: Packages
  url: packages/nooks-packages.yml
- group: commercial
  href: https://artifacts.apis.io/nooks/plans/nooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nooks-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nooks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nooks/agentic-access/nooks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nooks-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nooks/terms/nooks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nooks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nooks/privacy/nooks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nooks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nooks/eligibility/nooks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nooks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nooks/ai-preferences/nooks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nooks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nooks/data-license/nooks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nooks-data-license.yml
created: '2026-07-17'
description: Nooks is an AI-native revenue/sales engagement platform positioned as "The Agent Workspace for Intelligent Outbound," where sales representatives and AI agents collaborate on prospecting, sequencing, dialing, and coaching inside a single workspace. Its products include an AI Parallel Dialer, AI Sequencing, AI Coaching, Signals Intelligence, and a Virtual Salesfloor, aimed at helping revenue and SDR teams build more pipeline with less manual work. Nooks publishes a public Nooks Sequencing API (the "Nooks External API") documented with a Scalar-rendered OpenAPI 3.1.0 contract at developer.nooks.in, served from partner-api.nooks.in/v1, covering sequences, sequence steps, sequence states, prospects, accounts, notes, tasks, calls, call dispositions, emails, email templates, mailboxes, and users. Authentication accepts either a workspace-scoped `nooks-api-` API key or an OAuth 2.0 authorization-code + PKCE access token from oauth.nooks.in, with 24 published scopes, RFC 8414 authorization-server
  metadata, and a JWKS endpoint. Nooks also operates an OAuth-protected remote MCP server at mcp.nooks.in, a signed `call.logged` webhook, an Atlassian Statuspage at status.nooks.in, and a SafeBase trust center with SOC 2 Type 2, SOC 3, ISO/IEC 27001:2022, GDPR, CCPA, and EU-US DPF coverage plus a Bugcrowd responsible-disclosure program. Nooks is backed by Kleiner Perkins and runs its application at app.nooks.in.
finops:
- has_sources: true
  method: derived
  name: Nooks Finops
  primary_unit: ''
  service_category: ''
  slug: nooks-finops
  template: true
image: https://cdn.prod.website-files.com/697107c16c913fd77cf0aacd/69b2e1b1625a9e823d1edf5f_6995c9952aa828323555083c_OG%20Image%20(1).png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nooks.in over HTTP requiring OAuth.
  name: Nooks MCP Server
  slug: nooks-mcp-server
modified: '2026-09-16'
name: Nooks
nav: Providers
network: true
overview: 'Nooks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts API, Calls API, Emails API, and 13 more. Tagged areas include Company, Artificial Intelligence, Sales Engagement, Sales Dialer, and AI SDR.


  The Nooks catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nooks'' developer surface includes documentation, API reference, support, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: Nooks Plans Pricing
  plan_count: 0
  slug: nooks-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 8
  name: Nooks Rate Limits
  slug: nooks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Nooks API Rules
  rule_count: 73
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 9
  slug: nooks-rules
scopes:
- name: Nooks Scopes
  scope_count: 24
  slug: nooks-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.27
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 66.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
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
    score: 38.9
screenshot: https://apis.io/screenshots/nooks/nooks-2026-08-07T185457.png
security:
- kind: authentication
  name: Nooks Authentication
  slug: nooks-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Nooks Domain Security
  slug: nooks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nooks Vulnerability Disclosure
  slug: nooks-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: Nooks Trust Center
  slug: nooks-trust-center
  summary_line: SOC 2 Type 2, SOC 3, ISO/IEC 27001:2022, GDPR, CCPA, EU-US DPF
skill_count: 3
skills:
- name: Enroll a prospect in a Nooks sequence
  slug: nooks-enroll-prospect-in-sequence
  url: https://artifacts.apis.io/nooks/skills/nooks-enroll-prospect-in-sequence.md
- name: Ingest Nooks call and email activity
  slug: nooks-ingest-call-activity
  url: https://artifacts.apis.io/nooks/skills/nooks-ingest-call-activity.md
- name: Work a rep's Nooks task queue
  slug: nooks-work-the-task-queue
  url: https://artifacts.apis.io/nooks/skills/nooks-work-the-task-queue.md
slug: nooks
tags:
- Company
- Artificial Intelligence
- Sales Engagement
- Sales Dialer
- AI SDR
- Outbound Sales
- Sales Coaching
- Revenue Operations
- Sales Sequencing
- CRM Integration
- Agents
- MCP
website: https://www.nooks.ai
---
