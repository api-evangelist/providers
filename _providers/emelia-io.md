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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 70.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 105
  human_in_the_loop: 0
  name: Emelia Agentic Access
  operation_count: 176
  slug: emelia-io-agentic-access
  summary_line: 176 operations · 105 acting
api_count: 2
apis:
- description: Hosted remote MCP server (Streamable HTTP) that exposes the Emelia API and Inbox API as tools for Claude, ChatGPT, Cursor, VS Code and other MCP clients, authenticated by OAuth sign-in or an Emelia AP
  name: Emelia MCP Server
  slug: emelia-mcp-server
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Information about the account behind the API key.
  name: Emelia Account API
  slug: emelia-io-account-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: AI labels with a plain language condition, auto-draft and auto-reply.
  name: Emelia AI label rules API
  slug: emelia-io-ai-label-rules-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: Forward matching incoming emails automatically.
  name: Emelia Auto-forward rules API
  slug: emelia-io-auto-forward-rules-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: 'Account-wide blacklist of email addresses, domains and LinkedIn profiles, checked by the campaign engine before email and LinkedIn actions of every campaign (multichannel and legacy). The paths start '
  name: Emelia Blacklist API
  slug: emelia-io-blacklist-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Contacts of a multichannel campaign. For bulk imports prefer the Lists endpoints (`/lists/...`) and attach the list with `PATCH /advanced/campaigns/{campaignId}/recipients`.
  name: Emelia Campaign contacts API
  slug: emelia-io-campaign-contacts-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Activities, statistics, progress, manual tasks and exports of a multichannel campaign.
  name: Emelia Campaign tracking API
  slug: emelia-io-campaign-tracking-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: 'Multichannel campaigns (email, LinkedIn, WhatsApp, manual tasks): create, configure the sequence, attach lists and sending identities, start, pause, follow activities and statistics. These are the cam'
  name: Emelia Campaigns API
  slug: emelia-io-campaigns-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: Prepare drafts for a human, or send immediately.
  name: Emelia Drafts and sending API
  slug: emelia-io-drafts-and-sending-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Endpoints of the previous email-only campaign system (routes under /emails, plus /stats). They keep working for existing integrations, but new integrations should use the multichannel /advanced campai
  name: Emelia Email campaigns (legacy) API
  slug: emelia-io-email-campaigns-legacy-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Sending mailboxes connected to the account, their tracking domains and their warmup.
  name: Emelia Email providers API
  slug: emelia-io-email-providers-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: List, search, read, mark, trash and label emails.
  name: Emelia Emails API
  slug: emelia-io-emails-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Email Finder, Phone Finder and Email Verifier. Each call consumes credits and returns a `jobId`; poll the matching `GET .../{jobId}` route until `status` is `done` (or `error`). These routes are not s
  name: Emelia Enrichment tools API
  slug: emelia-io-enrichment-tools-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: Hide matching emails from the main inbox without moving them.
  name: Emelia Inbox filters API
  slug: emelia-io-inbox-filters-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: Manual labels. AI labels are listed here but managed through AI label rules.
  name: Emelia Labels API
  slug: emelia-io-labels-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Connect the LinkedIn accounts of your workspace with a secure link, follow their state and get notified when one disconnects.
  name: Emelia LinkedIn accounts API
  slug: emelia-io-linkedin-accounts-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Endpoints of the previous LinkedIn-only campaign system (routes under /linkedin, plus /stats/linkedin). New integrations should use the multichannel /advanced campaign endpoints.
  name: Emelia LinkedIn campaigns (legacy) API
  slug: emelia-io-linkedin-campaigns-legacy-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Read and answer the LinkedIn conversations of the accounts of your workspace, in one inbox for every account. **Typical flow** 1. List the conversations with `GET /linkedin-inbox/chats` (`unread=true`
  name: Emelia LinkedIn inbox API
  slug: emelia-io-linkedin-inbox-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Extract the people (or companies) of a LinkedIn search into a CSV, then optionally find their professional emails. **Typical flow** 1. Connect a LinkedIn account for scraping with `POST /linkedin-scra
  name: Emelia LinkedIn scraper API
  slug: emelia-io-linkedin-scraper-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Add, find, read, update and delete the contacts of a list. Contacts are sent as flat JSON objects (one key per field). Adding a contact to a list that is used by a campaign makes the contact enter tha
  name: Emelia List contacts API
  slug: emelia-io-list-contacts-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: 'Declare the custom variables (personalization fields) of your account before loading contacts, so that your keys land in the right variable. Custom variables are account-wide: they are shared by all y'
  name: Emelia List custom variables API
  slug: emelia-io-list-custom-variables-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: 'Follow and download the asynchronous exports started with `POST /lists/list/export` and `async: true`.'
  name: Emelia List exports API
  slug: emelia-io-list-exports-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Create, list, rename, delete and export contact lists. These endpoints are served by the lists service under `https://api.emelia.io/lists`. Authenticate with your raw API key in the `Authorization` he
  name: Emelia Lists API
  slug: emelia-io-lists-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: 'Read only reference data: connected mailboxes and signatures.'
  name: Emelia Mailboxes and signatures API
  slug: emelia-io-mailboxes-and-signatures-api
- baseURL: https://api.emelia.io
  baseurl_source: declared
  description: Upload files used in campaign steps. Uploaded files are stored with a PUBLIC URL.
  name: Emelia Uploads API
  slug: emelia-io-uploads-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: Saved filter trees, applied with `GET /emails?viewId=`.
  name: Emelia Views API
  slug: emelia-io-views-api
- baseURL: https://api.emelia.io/inbox/api/v1
  baseurl_source: declared
  description: 'Webhooks of your advanced (multichannel) campaigns. Register a URL on one campaign, or on all of them, with `POST /webhook`: Emelia then sends it a JSON POST each time a selected event happens, such a'
  name: Emelia Webhooks API
  slug: emelia-io-webhooks-api
artifact_total: 52
asyncapis:
- description: ''
  name: Emelia Io Webhooks
  slug: emelia-io-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.emelia.io`
- group: agent
  href: https://artifacts.apis.io/emelia-io/agentic-access/emelia-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emelia-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/emelia-io/rate-limits/emelia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emelia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emelia-io/plans/emelia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emelia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/rules/emelia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/emelia-io-rules.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/json-ld/emelia-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emelia-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/emelia-io/vocabulary/emelia-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emelia-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/emelia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/asyncapi/emelia-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emelia-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/data-model/emelia-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emelia-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/emelia-io/changelog/emelia-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emelia-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/conventions/emelia-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/emelia-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/conventions/emelia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emelia-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.emelia.io/docs/campaigns/legacy
- group: design
  href: https://artifacts.apis.io/emelia-io/lifecycle/emelia-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emelia-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/errors/emelia-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/emelia-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/errors/emelia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emelia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emelia-io/conformance/emelia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emelia-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emelia-io/llms/emelia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emelia-io-llms.txt
- group: build
  href: https://artifacts.apis.io/emelia-io/mcp/emelia-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/emelia-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/emelia-io/mcp/emelia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emelia-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emelia-io/well-known/emelia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emelia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/emelia-io/hosts/emelia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/emelia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/emelia-io/vendors/emelia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/emelia-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/emelia-io/packages/emelia-io-packages.yml
  title: ''
  type: SDKs
  url: packages/emelia-io-packages.yml
- group: build
  href: https://artifacts.apis.io/emelia-io/packages/emelia-io-packages.yml
  title: ''
  type: Packages
  url: packages/emelia-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/emelia-io/authentication/emelia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emelia-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/emelia-io/security/emelia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emelia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emelia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.emelia.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.emelia.io/docs/all-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.emelia.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://emelia.io/hub/category/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emelia-io
- group: commercial
  title: ''
  type: Pricing
  url: https://emelia.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emelia.io/privacy_policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emelia.io/cgv
- group: operate
  title: ''
  type: Roadmap
  url: https://emelia.userjot.com/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://v3.emelia.io/register?lng=en
- group: start
  title: ''
  type: Login
  url: https://v3.emelia.io/login?lng=en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emelia-io/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@emelia-cold-emailing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.emelia.io/docs/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://emelia.io/privacy_policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://emelia.io/privacy_policy
created: '2026-12-24'
description: Emelia is an all-in-one B2B prospecting platform, built by the Bridgers agency, that combines cold email and LinkedIn outreach, multichannel sequences, email warmup, lead scraping and enrichment (email finder, phone finder, email verifier) and a unified inbox. It publishes a REST API at api.emelia.io for campaigns, contact lists, enrichment, sending mailboxes, LinkedIn accounts, inbox and scraping, a separate Inbox API for reading, classifying and sending the emails of connected mailboxes, webhooks, and a hosted remote MCP server at mcp.emelia.io for AI agents.
image: https://emelia.io/images/og/en/home.png?v=2
json_schemas:
- name: Activity
  property_count: 9
  slug: emelia-io-activity
- name: AiLabelRule
  property_count: 11
  slug: emelia-io-ai-label-rule
- name: CampaignSettingsInput
  property_count: 18
  slug: emelia-io-campaign-settings-input
- name: CampaignStep
  property_count: 10
  slug: emelia-io-campaign-step
- name: CreateAiLabelRuleRequest
  property_count: 9
  slug: emelia-io-create-ai-label-rule-request
- name: CreateAutoForwardRuleRequest
  property_count: 5
  slug: emelia-io-create-auto-forward-rule-request
- name: CreateDraftRequest
  property_count: 9
  slug: emelia-io-create-draft-request
- name: EmailProvider
  property_count: 15
  slug: emelia-io-email-provider
- name: Email
  property_count: 25
  slug: emelia-io-email
- name: LinkedinInboxMessage
  property_count: 12
  slug: emelia-io-linkedin-inbox-message
- name: ListsList
  property_count: 20
  slug: emelia-io-lists-list
- name: SendEmailRequest
  property_count: 10
  slug: emelia-io-send-email-request
jsonld:
- class_count: 120
  name: Emelia Io Context
  property_count: 330
  slug: emelia-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.emelia.io requiring OAuth; 164 tools listed.
  name: Emelia MCP Server
  slug: emelia
modified: '2026-12-25'
name: Emelia
nav: Providers
network: true
overview: 'Emelia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Account API, AI label rules API, Auto-forward rules API, and 24 more. Tagged areas include Company, Sales Engagement, Cold Email, LinkedIn Automation, and Lead Generation.


  The Emelia catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Emelia''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Emelia Plans Pricing
  plan_count: 5
  slug: emelia-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: Emelia Rate Limits
  slug: emelia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Emelia API Rules
  rule_count: 66
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 10
  slug: emelia-io-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 66.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.89
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 86.1
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 66.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Emelia Authentication
  slug: emelia-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Emelia Domain Security
  slug: emelia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: emelia-io-enrich-contacts
  slug: emelia-io-enrich-contacts
  url: https://artifacts.apis.io/emelia-io/skills/emelia-io-enrich-contacts.md
- name: emelia-io-handle-campaign-replies
  slug: emelia-io-handle-campaign-replies
  url: https://artifacts.apis.io/emelia-io/skills/emelia-io-handle-campaign-replies.md
- name: emelia-io-launch-multichannel-campaign
  slug: emelia-io-launch-multichannel-campaign
  url: https://artifacts.apis.io/emelia-io/skills/emelia-io-launch-multichannel-campaign.md
- name: emelia-io-reply-from-unified-inbox
  slug: emelia-io-reply-from-unified-inbox
  url: https://artifacts.apis.io/emelia-io/skills/emelia-io-reply-from-unified-inbox.md
slug: emelia-io
tags:
- Company
- Sales Engagement
- Cold Email
- LinkedIn Automation
- Lead Generation
- Email Finder
- Prospecting
- MCP
website: https://emelia.io/
---
