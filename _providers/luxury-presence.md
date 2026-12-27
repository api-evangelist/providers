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
  - security
  - sandbox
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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Luxury Presence Agentic Access
  operation_count: 35
  slug: luxury-presence-agentic-access
  summary_line: 35 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.luxurypresence.com
  baseurl_source: declared
  description: The Agents API from Luxury Presence — 5 operation(s) for agents.
  name: Luxury Presence Agents API
  phrasing_intents:
  - id: AgentsController_handleGetAgents
    intent: List agents
    question: Which agents are listed on the website?
  - id: AgentsController_handlePostAgent
    intent: Create an agent
    question: How do I add a new agent with a license number?
  - id: AgentsController_handleGetAgent
    intent: Get an agent
    question: What are the details of one agent?
  - id: AgentsController_handlePatchAgent
    intent: Update an agent
    question: How do I change an agent's bio or website?
  - id: AgentsController_handleDeleteAgent
    intent: Delete an agent
    question: How do I remove an agent from the site?
  - id: AgentsController_handleBulkCreateAgents
    intent: Bulk create agents
    question: Can I add many agents in one request?
  - id: AgentsController_handleDeleteAgentSocialLink
    intent: Remove an agent's social link
    question: How do I remove one social link from an agent?
  - id: AgentsController_handleBulkDeleteAgent
    intent: Delete several agents
    question: Can I delete multiple agents in one call?
  phrasing_ops: 8
  slug: luxury-presence-agents-api
- baseURL: https://api.luxurypresence.com
  baseurl_source: declared
  description: The Media API from Luxury Presence — 1 operation(s) for media.
  name: Luxury Presence Media API
  phrasing_intents:
  - id: MediaReadController_getMedia
    intent: Get a media record by ID
    question: How do I fetch a single media record by its ID?
  phrasing_ops: 1
  slug: luxury-presence-media-api
- baseURL: https://api.luxurypresence.com
  baseurl_source: declared
  description: The Offices API from Luxury Presence — 5 operation(s) for offices.
  name: Luxury Presence Offices API
  phrasing_intents:
  - id: OfficesController_handleGetOffices
    intent: List offices
    question: Which offices are set up in Luxury Presence?
  - id: OfficesController_handlePostOffice
    intent: Create an office
    question: How do I add a new office with a photo and hours?
  - id: OfficesController_handleGetOffice
    intent: Get an office
    question: What are the details of one office?
  - id: OfficesController_handlePatchOffice
    intent: Update an office
    question: How do I change an office's phone number or hours?
  - id: OfficesController_handleDeleteOffice
    intent: Delete an office
    question: How do I remove an office?
  - id: OfficesController_handleBulkCreateOffices
    intent: Create offices in bulk
    question: Can I add many offices at once?
  - id: OfficesController_handleBulkDeleteOffice
    intent: Delete offices in bulk
    question: Can I delete several offices at once?
  - id: OfficesController_handleGetOfficeAgents
    intent: List an office's agents
    question: Who are the agents assigned to an office?
  phrasing_ops: 10
  slug: luxury-presence-offices-api
- baseURL: https://api.luxurypresence.com
  baseurl_source: declared
  description: The Teams API from Luxury Presence — 5 operation(s) for teams.
  name: Luxury Presence Teams API
  phrasing_intents:
  - id: TeamsController_handleGetTeams
    intent: List teams
    question: Which teams exist in our CMS?
  - id: TeamsController_handlePostTeam
    intent: Create a team
    question: How do I add a new team to the CMS?
  - id: TeamsController_handleGetTeam
    intent: Get a team
    question: What details are stored for one team?
  - id: TeamsController_handlePatchTeam
    intent: Update a team
    question: How do I change a team's phone number or website?
  - id: TeamsController_handleDeleteTeam
    intent: Delete a team
    question: How do I remove a team from the CMS?
  - id: TeamsController_handleGetTeamAgents
    intent: List a team's members
    question: Who are the agents on a particular team?
  - id: TeamsController_handleDeleteTeamAgents
    intent: Remove agents from a team
    question: How do I take agents off a team?
  - id: TeamsController_handlePostTeamAgents
    intent: Add agents to a team
    question: How do I assign agents to a team?
  phrasing_ops: 10
  slug: luxury-presence-teams-api
- baseURL: https://api.luxurypresence.com
  baseurl_source: declared
  description: The Webhooks API from Luxury Presence — 3 operation(s) for webhooks.
  name: Luxury Presence Webhooks API
  phrasing_intents:
  - id: WebhookController_createWebhook
    intent: Subscribe a URL to events
    question: How do I get CRM events sent to my own endpoint?
  - id: WebhookController_listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks are subscribed to my CRM account?
  - id: WebhookController_getWebhook
    intent: Get a webhook subscription
    question: What URL and events does a specific webhook subscribe to?
  - id: WebhookController_updateWebhook
    intent: Update a webhook subscription
    question: Can I change the URL or events of an existing webhook?
  - id: WebhookController_deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop events being sent to an endpoint?
  - id: WebhookController_exampleWebhookPayload
    intent: Preview a webhook payload
    question: What does a webhook payload look like for a given event?
  phrasing_ops: 6
  slug: luxury-presence-webhooks-api
artifact_total: 21
asyncapis:
- description: Outbound webhooks that deliver lead-activity events from Luxury Presence websites. Currently the `leads` event is supported. Subscriptions are managed through the Public API webhook endpoints (/crm/v1
  name: Luxury Presence Lead Activity Webhooks
  slug: luxury-presence-leads-asyncapi
collections:
- collection_type: open
  name: API Documentation Agents API
  slug: open-luxury-presence-agents-api
- collection_type: open
  name: API Documentation Agents Media API
  slug: open-luxury-presence-media-api
- collection_type: open
  name: API Documentation Agents Offices API
  slug: open-luxury-presence-offices-api
- collection_type: open
  name: API Documentation Agents Teams API
  slug: open-luxury-presence-teams-api
- collection_type: open
  name: API Documentation Agents Webhooks API
  slug: open-luxury-presence-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/luxury-presence/plans/luxury-presence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luxury-presence-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.luxurypresence.com/feed/
- group: other
  href: https://artifacts.apis.io/luxury-presence/overlays/luxury-presence-cms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/luxury-presence-cms-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.luxurypresence.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.luxurypresence.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.luxurypresence.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.luxurypresence.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.luxurypresence.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.luxurypresence.com/helpcenter/s/
- group: company
  title: ''
  type: Blog
  url: https://www.luxurypresence.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.luxurypresence.com/plans/
- group: start
  title: ''
  type: SignUp
  url: https://app.luxurypresence.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.luxurypresence.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luxurypresence.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/luxury-presence/llms/luxury-presence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luxury-presence-llms.txt
- group: agent
  href: https://artifacts.apis.io/luxury-presence/mcp/luxury-presence-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/luxury-presence-mcp.yml
- group: auth
  href: https://artifacts.apis.io/luxury-presence/authentication/luxury-presence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luxury-presence-authentication.yml
- group: agent
  href: https://artifacts.apis.io/luxury-presence/agentic-access/luxury-presence-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/luxury-presence-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/luxury-presence/security/luxury-presence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luxury-presence-domain-security.yml
- group: design
  href: https://artifacts.apis.io/luxury-presence/conventions/luxury-presence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/luxury-presence-conventions.yml
- group: design
  href: https://artifacts.apis.io/luxury-presence/errors/luxury-presence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/luxury-presence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/luxury-presence/lifecycle/luxury-presence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/luxury-presence-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/luxury-presence/sandbox/luxury-presence-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/luxury-presence-sandbox.yml
- group: design
  href: https://artifacts.apis.io/luxury-presence/conformance/luxury-presence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luxury-presence-conformance.yml
- group: design
  href: https://artifacts.apis.io/luxury-presence/data-model/luxury-presence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/luxury-presence-data-model.yml
- group: docs
  href: https://artifacts.apis.io/luxury-presence/asyncapi/luxury-presence-leads-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/luxury-presence-leads-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/luxury-presence/asyncapi/luxury-presence-leads-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/luxury-presence-leads-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/luxury-presence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/luxury-presence/terms/luxury-presence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luxury-presence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luxury-presence/privacy/luxury-presence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luxury-presence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/luxury-presence/eligibility/luxury-presence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luxury-presence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/luxury-presence/ai-preferences/luxury-presence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/luxury-presence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/luxury-presence/data-license/luxury-presence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/luxury-presence-data-license.yml
created: '2026-07-17'
description: Luxury Presence is the growth platform for residential real estate's top performers — real estate websites, AI CRM, SEO/GEO, paid ads management, AI lead nurture, collaborative search, and a branded client mobile app — serving 18,000+ agents, teams, and brokerages who have closed more than $450B in transaction volume. Its Public API (api.luxurypresence.com) is an API-key-secured REST CMS for managing agents, offices, teams, and their associated media, plus lead-activity webhooks signed with HMAC-SHA256. Documentation is hosted on a ReadMe developer hub that also exposes a hosted MCP server.
finops:
- has_sources: true
  method: derived
  name: Luxury Presence Finops
  primary_unit: ''
  service_category: ''
  slug: luxury-presence-finops
  template: true
image: https://www.luxurypresence.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at docs.luxurypresence.com over HTTP; 15 tools listed.
  name: Luxury Presence MCP Server
  slug: luxury-presence
modified: '2026-10-06'
name: Luxury Presence
nav: Providers
network: true
overview: 'Luxury Presence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Media API, Offices API, and 2 more. Tagged areas include Company, Vertical Software, Real Estate, PropTech, and CRM.


  The Luxury Presence catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Luxury Presence''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Luxury Presence Plans Pricing
  plan_count: 5
  slug: luxury-presence-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Luxury Presence API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 5
  slug: luxury-presence-rules
score:
  band: developing
  composite: 47.3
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
    base: 47.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.28
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 45.9
    discoverability: 71.7
    operational_transparency: 7.1
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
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
screenshot: https://apis.io/screenshots/luxury-presence/luxury-presence-2026-07-25T225740.png
security:
- kind: authentication
  name: Luxury Presence Authentication
  slug: luxury-presence-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Luxury Presence Domain Security
  slug: luxury-presence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Manage an office roster
  slug: luxury-presence-manage-office-roster
  url: https://artifacts.apis.io/luxury-presence/skills/luxury-presence-manage-office-roster.md
- name: Onboard agents to Luxury Presence
  slug: luxury-presence-onboard-agents
  url: https://artifacts.apis.io/luxury-presence/skills/luxury-presence-onboard-agents.md
- name: Subscribe to lead-activity webhooks
  slug: luxury-presence-subscribe-lead-webhooks
  url: https://artifacts.apis.io/luxury-presence/skills/luxury-presence-subscribe-lead-webhooks.md
slug: luxury-presence
tags:
- Company
- Vertical Software
- Real Estate
- PropTech
- CRM
- Marketing
- Websites
- Webhook
- Lead Generation
website: https://www.luxurypresence.com/
---
