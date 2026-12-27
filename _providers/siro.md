---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 1
  name: Siro Agentic Access
  operation_count: 213
  slug: siro-agentic-access
  summary_line: 213 operations · 110 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://functions.siro.ai/api-externalApi
  baseurl_source: declared
  description: The Audit API from Siro — 1 operation(s) for audit.
  name: Siro Audit API
  phrasing_intents:
  - id: getV1AuditLogs
    intent: List audit log entries
    question: Who changed what in my organization and when?
  phrasing_ops: 1
  slug: siro-audit-api
- baseURL: https://functions.siro.ai/api-externalApi
  baseurl_source: declared
  description: The Core API from Siro — 23 operation(s) for core.
  name: Siro Core API
  slug: siro-core-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Folders API from Siro — 2 operation(s) for folders.
  name: Siro Folders API
  phrasing_intents:
  - id: getV1Folders
    intent: List a user's folders
    question: What folders does a user have in Siro?
  - id: postV1Folders
    intent: Create a folder
    question: How do I create a folder to organize recordings?
  - id: deleteV1Folders
    intent: Delete a folder and its items
    question: How do I delete a folder and everything in it?
  - id: getV1FoldersByIdItems
    intent: List the items in a folder
    question: What recordings are in a particular folder?
  - id: postV1FoldersByIdItems
    intent: Add a recording to a folder
    question: How do I put a recording into a folder?
  - id: deleteV1FoldersByIdItems
    intent: Remove an item from a folder
    question: How do I take a recording out of a folder?
  phrasing_ops: 6
  slug: siro-folders-api
- baseURL: https://functions.siro.ai/api-externalApi
  baseurl_source: declared
  description: The Integrations API from Siro — 21 operation(s) for integrations.
  name: Siro Integrations API
  phrasing_intents:
  - id: getV1IntegrationsAccountsById
    intent: Get an account
    question: How do I look up one account by ID?
  - id: putV1IntegrationsAccountsById
    intent: Update an account
    question: Can I change an account's latitude and longitude?
  - id: deleteV1IntegrationsAccountsById
    intent: Delete an account
    question: How do I delete an account?
  - id: getV1IntegrationsAccounts
    intent: List accounts
    question: Which accounts have been synced?
  - id: postV1IntegrationsAccounts
    intent: Create an account
    question: How do I create an account from an external system ID?
  - id: getV1IntegrationsOpportunitiesById
    intent: Get an opportunity
    question: How do I look up one opportunity by ID?
  - id: deleteV1IntegrationsOpportunitiesById
    intent: Delete an opportunity
    question: How do I delete an opportunity?
  - id: getV1IntegrationsOpportunities
    intent: List opportunities
    question: Which opportunities have been synced?
  phrasing_ops: 32
  slug: siro-integrations-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Agents API from Siro — 3 operation(s) for agents.
  name: Siro Agents API
  phrasing_intents:
  - id: postV1AgentsRun
    intent: Run an AI agent query
    question: How do I ask an AI agent a question over the API?
  - id: getV1Agents
    intent: List AI agents
    question: Which AI agents are available on the platform?
  - id: getV1AgentsModels
    intent: List LLM models for agents
    question: Which large language models can I choose for an agent?
  phrasing_ops: 3
  slug: siro-agents-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Billing Graph API from Siro — 10 operation(s) for billing graph.
  name: Siro Billing Graph API
  phrasing_intents:
  - id: postV1BillingGraphAccounts
    intent: Create a billing account from a customer
    question: How do I create a billing account for a customer's Stripe subscription?
  - id: getV1BillingGraphMeOrganizationBillingAccounts
    intent: List my organization's billing links
    question: Which billing accounts are linked to the organizations I administer?
  - id: getV1BillingGraphMeAccounts
    intent: List billing accounts I can see
    question: What billing accounts am I allowed to view?
  - id: getV1BillingGraphAccountsById
    intent: Get a billing account
    question: How do I look up one billing account by id?
  - id: patchV1BillingGraphAccountsById
    intent: Update a billing account's seats or dates
    question: How do I change the seat capacity on an existing billing account?
  - id: deleteV1BillingGraphAccountsById
    intent: Cancel a billing account
    question: How do I cancel a billing account so its teams lose their seats?
  - id: postV1BillingGraphAccountsByIdReactivate
    intent: Reactivate a cancelled billing account
    question: How do I bring back a billing account I cancelled earlier?
  - id: putV1BillingGraphAccountsByIdOrganizationsByOrganizationId
    intent: Link an organization to a billing account
    question: How do I attach an organization to a billing account and give it seats?
  phrasing_ops: 14
  slug: siro-billing-graph-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  conformant_ops: 0
  description: The Docs API from Siro — 1 operation(s) for docs.
  name: Siro Docs API
  phrasing_intents:
  - id: getV1DocsSwaggerJson
    intent: Get the OpenAPI specification
    question: Where can I download the OpenAPI specification as JSON?
  phrasing_ops: 1
  slug: siro-docs-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Halftime API from Siro — 1 operation(s) for halftime.
  name: Siro Halftime API
  phrasing_intents:
  - id: postV1HalftimeReports
    intent: Generate a halftime report for a recording
    question: Can I get a halftime summary of a call while it's still in progress?
  phrasing_ops: 1
  slug: siro-halftime-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Intercom API from Siro — 1 operation(s) for intercom.
  name: Siro Intercom API
  phrasing_intents:
  - id: postV1IntercomHash
    intent: Generate an Intercom identity hash
    question: How do I verify a user's identity in Intercom with a hash?
  phrasing_ops: 1
  slug: siro-intercom-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Invoices API from Siro — 1 operation(s) for invoices.
  name: Siro Invoices API
  phrasing_intents:
  - id: getV1InvoicesLineItems
    intent: Get invoice line item quantities and amounts
    question: How many units of each line item are on every invoice?
  phrasing_ops: 1
  slug: siro-invoices-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Jobs API from Siro — 3 operation(s) for jobs.
  name: Siro Jobs API
  phrasing_intents:
  - id: getV1JobsSiroNoticedResults
    intent: List my SiroNoticed results
    question: What SiroNoticed results has my account generated most recently?
  - id: getV1JobsSiroNoticed
    intent: List my SiroNoticed jobs
    question: Which SiroNoticed jobs have I scheduled?
  - id: postV1JobsSiroNoticed
    intent: Schedule a SiroNoticed job
    question: How do I schedule a SiroNoticed job that runs on a cron schedule?
  - id: patchV1JobsSiroNoticedById
    intent: Update a SiroNoticed job
    question: How do I change the cron schedule of an existing SiroNoticed job?
  - id: deleteV1JobsSiroNoticedById
    intent: Delete a SiroNoticed job
    question: Can I delete a SiroNoticed job I no longer need?
  phrasing_ops: 5
  slug: siro-jobs-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Licenses API from Siro — 1 operation(s) for licenses.
  name: Siro Licenses API
  phrasing_intents:
  - id: getV1LicensesRemaining
    intent: Count remaining licenses
    question: How many licenses are left in my organization?
  phrasing_ops: 1
  slug: siro-licenses-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Portal API from Siro — 1 operation(s) for portal.
  name: Siro Portal API
  phrasing_intents:
  - id: postV1PortalSession
    intent: Open a customer's billing portal
    question: How does a customer change their subscription or payment method?
  phrasing_ops: 1
  slug: siro-portal-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Sessions API from Siro — 4 operation(s) for sessions.
  name: Siro Sessions API
  phrasing_intents:
  - id: getV1Sessions
    intent: List my chat sessions
    question: Which of my past chat sessions exist?
  - id: getV1SessionsBySessionId
    intent: Get the full message history of a session
    question: How do I see every question and answer in a chat session?
  - id: patchV1SessionsBySessionId
    intent: Rename a chat session
    question: How do I rename a chat session?
  - id: deleteV1SessionsBySessionId
    intent: Delete a chat session
    question: Can I delete a chat session I no longer need?
  - id: patchV1SessionsBySessionIdInvocationsByInvocationIdFeedback
    intent: Give thumbs feedback on an ADK turn
    question: How do I thumbs-up or thumbs-down an ADK invocation?
  - id: patchV1SessionsBySessionIdMessagesByMessageIdFeedback
    intent: Give thumbs feedback on a chat message
    question: Can I thumbs-up or thumbs-down a specific chat message?
  phrasing_ops: 6
  slug: siro-sessions-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Subscription API from Siro — 1 operation(s) for subscription.
  name: Siro Subscription API
  phrasing_intents:
  - id: putV1Subscription
    intent: Change a subscription's license quantity
    question: How do I increase the number of licenses on a subscription?
  phrasing_ops: 1
  slug: siro-subscription-api
- baseURL: https://api.siro.ai
  baseurl_source: contract
  description: The Suggested Questions API from Siro — 1 operation(s) for suggested questions.
  name: Siro Suggested Questions API
  phrasing_intents:
  - id: postV1SuggestedQuestions
    intent: Generate suggested questions for an entrypoint
    question: How do I get suggested questions for a given entrypoint?
  phrasing_ops: 1
  slug: siro-suggested-questions-api
artifact_total: 31
collections:
- collection_type: open
  name: Swagger Audit API
  slug: open-siro-audit-api
- collection_type: open
  name: Swagger Audit Core API
  slug: open-siro-core-api
- collection_type: open
  name: Swagger Audit Folders API
  slug: open-siro-folders-api
- collection_type: open
  name: Swagger Audit Integrations API
  slug: open-siro-integrations-api
common:
- group: other
  href: https://artifacts.apis.io/siro/capabilities/siro-capability-edges.yml
  title: Siro Business Capability Map
  type: CapabilityMap
  url: capabilities/siro-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/siro/overlays/siro-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/siro-platform-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/siro/agentic-access/siro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/siro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/siro/security/siro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siro.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.siro.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.siro.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.siro.ai/api-references/get-recordings
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.siro.ai/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.siro.ai/phones-integration-getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.siro.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.siro.ai/insights
- group: start
  title: ''
  type: Login
  url: https://app.siro.ai/
- group: build
  title: ''
  type: Integrations
  url: https://www.siro.ai/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.siro.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.siro.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.siro.ai/
- group: agent
  href: https://artifacts.apis.io/siro/llms/siro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siro-llms.txt
- group: auth
  href: https://artifacts.apis.io/siro/authentication/siro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/siro-authentication.yml
- group: design
  href: https://artifacts.apis.io/siro/asyncapi/siro-webhooks.json
  title: ''
  type: Webhooks
  url: asyncapi/siro-webhooks.json
- group: operate
  href: https://artifacts.apis.io/siro/rate-limits/siro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/siro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/siro/errors/siro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/siro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/siro/conventions/siro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/siro-conventions.yml
- group: design
  href: https://artifacts.apis.io/siro/lifecycle/siro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/siro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/siro/data-model/siro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/siro-data-model.yml
- group: design
  href: https://artifacts.apis.io/siro/conformance/siro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/siro/mcp/siro-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/siro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/siro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/siro/overlays/siro-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/siro-external-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/siro/well-known/siro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siro-well-known.yml
- group: other
  href: https://artifacts.apis.io/siro/a2a/siro-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/siro-a2a.yml
- group: build
  href: https://artifacts.apis.io/siro/mcp/siro-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/siro-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/siro/packages/siro-packages.yml
  title: ''
  type: Packages
  url: packages/siro-packages.yml
- group: build
  href: https://artifacts.apis.io/siro/packages/siro-packages.yml
  title: ''
  type: SDKs
  url: packages/siro-packages.yml
- group: commercial
  href: https://artifacts.apis.io/siro/plans/siro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siro-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.siro.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/siro-ai
- group: operate
  title: ''
  type: Contact
  url: mailto:support@siro.ai
- group: commercial
  href: https://artifacts.apis.io/siro/terms/siro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/siro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/siro/privacy/siro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/siro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/siro/compliance/siro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/siro-compliance.yml
- group: other
  href: https://artifacts.apis.io/siro/eligibility/siro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/siro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/siro/ai-preferences/siro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/siro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/siro/data-license/siro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/siro-data-license.yml
created: '2026-07-17'
description: 'Siro is an AI sales coaching platform for in-person and field sales teams. Reps record their live sales conversations from the Siro mobile app, and Siro transcribes each conversation, surfaces coaching insights, generates scorecards and summaries, and extracts structured fields (budget, objections, decision makers, timelines) that are pushed back into the team''s CRM. Siro publishes a documented REST API and webhook surface that enables fully bidirectional, custom CRM integrations: syncing appointments/engagements, opportunities and accounts into Siro, matching recordings to CRM entities, and pulling recording details, summaries, entity extractions and coaching scorecards back out. The platform ships prebuilt integrations for Salesforce, HubSpot, Microsoft Dynamics, Pipedrive, Zoho, SalesRabbit, Leap SalesPro, Hatch, CompanyCam and a range of dealership DMS and home-services tools. Siro is backed by CRV and Index Ventures.'
finops:
- has_sources: true
  method: derived
  name: Siro Finops
  primary_unit: ''
  service_category: ''
  slug: siro-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/siro.png
layout: provider
modified: '2026-08-13'
name: Siro
nav: Providers
network: true
overview: 'Siro publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Audit API, Core API, Folders API, and 13 more. Tagged areas include Company, Sales, Sales Coaching, Conversation Intelligence, and Field Sales.


  The Siro catalog on APIs.io includes 1 Spectral governance ruleset.


  Siro''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, authentication, and 37 more developer resources.'
plans:
- name: Siro Plans Pricing
  plan_count: 0
  slug: siro-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Siro Rate Limits
  slug: siro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Siro API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 5
    warn: 8
  slug: siro-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 54.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.46
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 49.9
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 12.5
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/siro/siro-2026-08-17T081908.png
security:
- kind: authentication
  name: Siro Authentication
  slug: siro-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Siro Domain Security
  slug: siro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Siro Trust Center
  slug: siro-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
skill_count: 3
skills:
- name: Pull recording summaries and AI entity extractions
  slug: siro-pull-conversation-insights
  url: https://artifacts.apis.io/siro/skills/siro-pull-conversation-insights.md
- name: Siro
  slug: siro-siro-skill
  url: https://artifacts.apis.io/siro/skills/siro-siro-skill.md
- name: Sync CRM engagements and link Siro recordings
  slug: siro-sync-crm-and-link-recordings
  url: https://artifacts.apis.io/siro/skills/siro-sync-crm-and-link-recordings.md
slug: siro
tags:
- Company
- Sales
- Sales Coaching
- Conversation Intelligence
- Field Sales
- CRM
- Artificial Intelligence
- Speech-to-Text
- Webhook
- Integration
- A2A
website: https://siro.ai/
---
