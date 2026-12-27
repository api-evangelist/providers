---
access_model:
  confidence: high
  label: Self-serve signup, paid from $99/month
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - authentication
  - plans
  trial: true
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Gojiberry AI Agentic Access
  operation_count: 51
  slug: gojiberry-ai-agentic-access
  summary_line: 51 operations · 23 acting
api_count: 1
apis:
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The AppExternal API from Gojiberry AI — 2 operation(s) for appexternal.
  name: Gojiberry AI AppExternal API
  phrasing_intents:
  - id: AppExternalController_getHello
    intent: Say hello to the external app API
    question: How do I test that the external app API is reachable?
  - id: AppExternalController_healthCheck
    intent: Check the external app API health
    question: Is the external app API up and responding?
  phrasing_ops: 2
  slug: gojiberry-ai-appexternal-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The Campaigns API from Gojiberry AI — 2 operation(s) for campaigns.
  name: Gojiberry AI Campaigns API
  phrasing_intents:
  - id: CampaignExternalController_create
    intent: Create an outreach campaign
    question: How do I create a campaign that sends LinkedIn invitations and emails?
  - id: CampaignExternalController_findAll
    intent: List outreach campaigns
    question: Which campaigns are set up for outreach?
  - id: CampaignExternalController_findOne
    intent: Get one campaign
    question: What steps and lists does a specific campaign use?
  - id: CampaignExternalController_update
    intent: Update a campaign's steps or lists
    question: Can I change the message text in a campaign's steps?
  - id: CampaignExternalController_remove
    intent: Delete a campaign
    question: How do I permanently delete a campaign?
  - id: CampaignExternalController_findLogs
    intent: Get a campaign's outreach logs
    question: Which actions has a campaign taken on each contact?
  - id: CampaignExternalController_findQueue
    intent: View a LinkedIn campaign's scheduled queue
    question: What LinkedIn actions are queued for a multi-channel campaign?
  - id: CampaignExternalController_findEmailQueue
    intent: View an email-only campaign's scheduled queue
    question: Which emails are scheduled for an email-only campaign?
  phrasing_ops: 9
  slug: gojiberry-ai-campaigns-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The Contacts API from Gojiberry AI — 5 operation(s) for contacts.
  name: Gojiberry AI Contacts API
  phrasing_intents:
  - id: ContactExternalController_create
    intent: Add a contact from a LinkedIn profile
    question: How do I add a person from their LinkedIn profile to a list?
  - id: ContactExternalController_findMany
    intent: List contacts with filtering
    question: How do I find contacts that came in from a particular agent?
  - id: ContactExternalController_update
    intent: Update a contact's details
    question: How do I change a contact's job title or company?
  - id: ContactExternalController_delete
    intent: Delete a contact permanently
    question: How do I permanently remove a contact so it's not imported again?
  - id: ContactExternalController_findOne
    intent: Get one contact
    question: How do I look up a single contact by ID?
  - id: ContactExternalController_addManyToList
    intent: Add contacts to a list
    question: How do I add several contacts to a list at once?
  - id: ContactExternalController_removeManyFromList
    intent: Remove contacts from a list
    question: How do I take contacts out of a list without deleting them?
  - id: ContactExternalController_getIntentTypeCounts
    intent: Count contacts by intent type
    question: How many contacts fall into each intent type?
  phrasing_ops: 15
  slug: gojiberry-ai-contacts-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The Lead source agents API from Gojiberry AI — 3 operation(s) for lead source agents.
  name: Gojiberry AI Lead source agents API
  phrasing_intents:
  - id: AgentExternalController_create
    intent: Create a lead source agent
    question: How do I build an AI agent that sources leads matching my ideal customer profile?
  - id: AgentExternalController_findAll
    intent: List my lead source agents
    question: Which lead source agents have I set up?
  - id: AgentExternalController_findOne
    intent: Get one lead source agent
    question: What are the settings of a specific lead source agent?
  - id: AgentExternalController_update
    intent: Update a lead source agent
    question: Can I change the job titles a lead source agent targets?
  - id: AgentExternalController_delete
    intent: Delete a lead source agent
    question: How do I permanently stop a lead source agent?
  - id: AgentExternalController_findLogs
    intent: Get a lead source agent's run logs
    question: How many leads did my source agent import last week?
  phrasing_ops: 6
  slug: gojiberry-ai-lead-source-agents-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The Lists API from Gojiberry AI — 2 operation(s) for lists.
  name: Gojiberry AI Lists API
  phrasing_intents:
  - id: ListExternalController_create
    intent: Create a contact list
    question: How do I create a new list for my agents to import leads into?
  - id: ListExternalController_findAll
    intent: List my contact lists
    question: Which lists do I have for my agents to import leads into?
  - id: ListExternalController_findOne
    intent: Get one contact list
    question: What contacts are in a specific list?
  phrasing_ops: 3
  slug: gojiberry-ai-lists-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The Organization API from Gojiberry AI — 2 operation(s) for organization.
  name: Gojiberry AI Organization API
  phrasing_intents:
  - id: OrganizationExternalController_getOrganization
    intent: Get my organization
    question: Which organization does my API key belong to?
  - id: OrganizationExternalController_getOrganizationMembers
    intent: List organization members
    question: Who are the members of my organization?
  phrasing_ops: 2
  slug: gojiberry-ai-organization-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The Unibox API from Gojiberry AI — 4 operation(s) for unibox.
  name: Gojiberry AI Unibox API
  phrasing_intents:
  - id: UniboxExternalController_getMessagesByContactId
    intent: Get a contact's Unibox messages
    question: How do I see the Unibox messages with a specific contact?
  - id: UniboxExternalController_getThreads
    intent: List Unibox threads
    question: Which Unibox threads have I seen or ignored?
  - id: UniboxExternalController_getThreadMessages
    intent: Get messages in a Unibox thread
    question: How do I read the full message history of one Unibox thread?
  - id: UniboxExternalController_sendMessage
    intent: Send a message in a Unibox thread
    question: How do I reply to a conversation through Unibox?
  - id: UniboxExternalController_downloadAttachment
    intent: Download an attachment from a Unibox message
    question: How do I download an attachment from a Unibox message?
  phrasing_ops: 5
  slug: gojiberry-ai-unibox-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The User API from Gojiberry AI — 2 operation(s) for user.
  name: Gojiberry AI User API
  phrasing_intents:
  - id: UserExternalController_getMe
    intent: Get the authenticated user
    question: Who am I authenticated as in Gojiberry?
  - id: UserExternalController_getMyPermissions
    intent: Get the authenticated user's permissions
    question: What permissions does the current user have?
  phrasing_ops: 2
  slug: gojiberry-ai-user-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The Directory API from Gojiberry AI — 6 operation(s) for directory.
  name: Gojiberry AI Directory API
  phrasing_intents:
  - id: DirectoryExternalController_getIndustries
    intent: List suggested industries for filtering
    question: Which industries can I use to filter my lead search?
  - id: DirectoryExternalController_getLocations
    intent: List suggested locations for filtering
    question: What locations can I filter leads by?
  - id: DirectoryExternalController_search
    intent: Search leads with filters (free preview)
    question: How do I find leads matching a job title, company or location?
  - id: DirectoryExternalController_reveal
    intent: Reveal full lead data from search results
    question: How do I get the full data for leads I found in a search?
  - id: DirectoryExternalController_searchCompanies
    intent: Search companies with filters (free preview)
    question: How do I find companies by size, industry or headquarters?
  - id: DirectoryExternalController_revealCompanies
    intent: Reveal full company data from search results
    question: How do I get the full data for companies I found in a search?
  phrasing_ops: 6
  slug: gojiberry-ai-directory-api
- baseURL: https://ext.gojiberry.ai
  baseurl_source: declared
  description: The Email Seat API from Gojiberry AI — 1 operation(s) for email seat.
  name: Gojiberry AI Email Seat API
  phrasing_intents:
  - id: EmailSeatExternalController_getEmailSeats
    intent: List connected email seats
    question: Which Gmail or Outlook mailboxes are connected to my account?
  phrasing_ops: 1
  slug: gojiberry-ai-email-seat-api
artifact_total: 32
asyncapis:
- description: ''
  name: Gojiberry Ai Webhooks
  slug: gojiberry-ai-webhooks
collections:
- collection_type: open
  name: Gojiberry AI - External AppExternal API
  slug: open-gojiberry-ai-appexternal-api
- collection_type: open
  name: Gojiberry AI - External AppExternal Campaigns API
  slug: open-gojiberry-ai-campaigns-api
- collection_type: open
  name: Gojiberry AI - External AppExternal Contacts API
  slug: open-gojiberry-ai-contacts-api
- collection_type: open
  name: Gojiberry AI - External AppExternal Lead source agents API
  slug: open-gojiberry-ai-lead-source-agents-api
- collection_type: open
  name: Gojiberry AI - External AppExternal Lists API
  slug: open-gojiberry-ai-lists-api
- collection_type: open
  name: Gojiberry AI - External AppExternal Organization API
  slug: open-gojiberry-ai-organization-api
- collection_type: open
  name: Gojiberry AI - External AppExternal Unibox API
  slug: open-gojiberry-ai-unibox-api
- collection_type: open
  name: Gojiberry AI - External AppExternal User API
  slug: open-gojiberry-ai-user-api
common:
- group: other
  href: https://artifacts.apis.io/gojiberry-ai/capabilities/gojiberry-ai-capability-edges.yml
  title: Gojiberry AI Business Capability Map
  type: CapabilityMap
  url: capabilities/gojiberry-ai-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://gojiberry.ai/blog
- group: agent
  href: https://artifacts.apis.io/gojiberry-ai/agentic-access/gojiberry-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gojiberry-ai-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://gojiberry.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ext.gojiberry.ai/documentation
- group: start
  title: ''
  type: Portal
  url: https://app.gojiberry.ai
- group: docs
  title: ''
  type: Documentation
  url: https://ext.gojiberry.ai/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://ext.gojiberry.ai/documentation
- group: auth
  href: https://artifacts.apis.io/gojiberry-ai/authentication/gojiberry-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gojiberry-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gojiberry-ai/mcp/gojiberry-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gojiberry-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/gojiberry-ai/mcp/gojiberry-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gojiberry-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/gojiberry-ai/scopes/gojiberry-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gojiberry-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/gojiberry-ai/well-known/gojiberry-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gojiberry-ai-well-known.yml
- group: build
  href: https://artifacts.apis.io/gojiberry-ai/packages/gojiberry-ai-packages.yml
  title: ''
  type: Packages
  url: packages/gojiberry-ai-packages.yml
- group: commercial
  href: https://artifacts.apis.io/gojiberry-ai/plans/gojiberry-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gojiberry-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gojiberry-ai/conventions/gojiberry-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gojiberry-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gojiberry-ai/rate-limits/gojiberry-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gojiberry-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gojiberry-ai/lifecycle/gojiberry-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gojiberry-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gojiberry.ai/
- group: design
  href: https://artifacts.apis.io/gojiberry-ai/conformance/gojiberry-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gojiberry-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/gojiberry-ai/data-model/gojiberry-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gojiberry-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/gojiberry-ai/asyncapi/gojiberry-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gojiberry-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/gojiberry-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/gojiberry-ai/security/gojiberry-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gojiberry-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gojiberry-ai/llms/gojiberry-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gojiberry-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/gojiberry-ai/overlays/gojiberry-ai-external-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gojiberry-ai-external-overlay.yaml
- group: design
  href: https://artifacts.apis.io/gojiberry-ai/errors/gojiberry-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gojiberry-ai-problem-types.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://gojiberry.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.gojiberry.ai/registration
- group: start
  title: ''
  type: Login
  url: https://app.gojiberry.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gojiberry.ai/general-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gojiberry.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://gojiberry.ai/faq
- group: company
  title: ''
  type: Blog
  url: https://blog.gojiberry.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Gojiberry-ai
- group: other
  title: ''
  type: X
  url: https://x.com/gojiberryai
- group: commercial
  href: https://artifacts.apis.io/gojiberry-ai/terms/gojiberry-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gojiberry-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gojiberry-ai/privacy/gojiberry-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gojiberry-ai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/gojiberry-ai/ai-preferences/gojiberry-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gojiberry-ai-ai-preferences.yml
created: '2026-07-17'
description: Gojiberry AI is a Y Combinator-backed (P26), EU-hosted AI sales development platform that turns a company website into an autonomous go-to-market agent. The agent detects buying and social intent signals, scores prospects against an ideal customer profile, builds warm-lead lists, and runs multichannel (email and LinkedIn) outreach automatically. Gojiberry exposes a REST External API at ext.gojiberry.ai for programmatic access to contacts, campaigns, lists, lead-source agents, and the unified LinkedIn/email inbox (Unibox), plus a hosted Model Context Protocol (MCP) server so agents like Claude can run outreach and pull pipeline insights conversationally. Trusted by 2,000+ sales and GTM teams worldwide.
finops:
- has_sources: true
  method: derived
  name: Gojiberry AI Finops
  primary_unit: subscription
  service_category: ''
  slug: gojiberry-ai-finops
  template: false
image: https://framerusercontent.com/images/0PsnqRXKIijGaB8ooIkfAThxHs.png
layout: provider
mcp_servers:
- description: Hosted MCP server that lets an AI client (e.g. Claude) run multichannel outbound, find and score warm leads, draft personalized messages, and pull pipeline insights from Gojiberry conversationally.
  name: Gojiberry AI
  slug: gojiberry-ai
modified: '2026-10-06'
name: Gojiberry AI
nav: Providers
network: true
overview: 'Gojiberry AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AppExternal API, Campaigns API, Contacts API, and 7 more. Tagged areas include Company, Sales, Lead Generation, Sales Intelligence, and AI Agents.


  The Gojiberry AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gojiberry AI''s developer surface includes engineering blog, developer portal, documentation, API reference, authentication, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Gojiberry AI Plans Pricing
  plan_count: 2
  slug: gojiberry-ai-plans-pricing
- name: Gojiberry AI Price Estimates
  plan_count: 0
  slug: gojiberry-ai-price-estimates
random_paper: 20
rate_limits:
- limit_count: 1
  name: Gojiberry AI Rate Limits
  slug: gojiberry-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Gojiberry AI API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 7
  slug: gojiberry-ai-rules
scopes:
- name: Gojiberry AI Scopes
  scope_count: 2
  slug: gojiberry-ai-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 51.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.7
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 63.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/gojiberry-ai/gojiberry-ai-2026-07-25T220016.png
security:
- kind: authentication
  name: Gojiberry AI Authentication
  slug: gojiberry-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Gojiberry AI Domain Security
  slug: gojiberry-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Enrich a contact and send a LinkedIn message
  slug: gojiberry-ai-enrich-and-message-contact
  url: https://artifacts.apis.io/gojiberry-ai/skills/gojiberry-ai-enrich-and-message-contact.md
- name: Find warm leads and build a list
  slug: gojiberry-ai-find-and-list-warm-leads
  url: https://artifacts.apis.io/gojiberry-ai/skills/gojiberry-ai-find-and-list-warm-leads.md
- name: Manage campaigns and lead-source agents
  slug: gojiberry-ai-manage-campaigns-and-agents
  url: https://artifacts.apis.io/gojiberry-ai/skills/gojiberry-ai-manage-campaigns-and-agents.md
slug: gojiberry-ai
tags:
- Company
- Sales
- Lead Generation
- Sales Intelligence
- AI Agents
- Outbound
- Go-To-Market
- Prospecting
- LinkedIn
- CRM
website: https://gojiberry.ai
---
