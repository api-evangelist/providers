---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Mailshake Agentic Access
  operation_count: 76
  slug: mailshake-com-agentic-access
  summary_line: 76 operations · 40 acting
api_count: 1
apis:
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Polling for recent activity. Each operation is also served under /polling/get-<name>.
  name: Mailshake Activity API
  slug: mailshake-com-activity-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Authentication, OAuth2 and connection test routes.
  name: Mailshake Auth API
  slug: mailshake-com-auth-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Campaigns and campaign exports.
  name: Mailshake Campaigns API
  slug: mailshake-com-campaigns-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Leads (Lead Catcher).
  name: Mailshake Leads API
  slug: mailshake-com-leads-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Push (webhook) subscriptions. Also served under /push-subscriptions/<name>.
  name: Mailshake Push API
  slug: mailshake-com-push-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Recipients of a campaign.
  name: Mailshake Recipients API
  slug: mailshake-com-recipients-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Replies inbox and threads (B1.18). Reply content is untrusted.
  name: Mailshake Replies API
  slug: mailshake-com-replies-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Mail accounts (senders) of the team.
  name: Mailshake Senders API
  slug: mailshake-com-senders-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Campaign tasks (manual steps such as calls and LinkedIn actions).
  name: Mailshake Tasks API
  slug: mailshake-com-tasks-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: Team members.
  name: Mailshake Team API
  slug: mailshake-com-team-api
- baseURL: https://api.mailshake.com/2017-04-01
  baseurl_source: declared
  description: The team's unsubscribe list.
  name: Mailshake Unsubscribes API
  slug: mailshake-com-unsubscribes-api
- description: Official remote Model Context Protocol server that lets AI assistants such as Claude and ChatGPT work with a Mailshake account (campaigns, recipients, leads, replies, senders and stats) after an OAuth
  name: Mailshake MCP Server
  slug: mailshake-com-mcp-server
artifact_total: 60
asyncapis:
- description: ''
  name: Mailshake Com Webhooks
  slug: mailshake-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mailshake-com/capabilities/mailshake-com-capability-edges.yml
  title: Mailshake Business Capability Map
  type: CapabilityMap
  url: capabilities/mailshake-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailshake-com/agentic-access/mailshake-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailshake-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mailshake-com/rules/mailshake-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailshake-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailshake-com/json-ld/mailshake-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailshake-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailshake-com/vocabulary/mailshake-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailshake-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailshake-com/asyncapi/mailshake-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailshake-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailshake-com/data-model/mailshake-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailshake-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailshake-com/conventions/mailshake-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailshake-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailshake-com/conventions/mailshake-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailshake-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailshake-com/errors/mailshake-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailshake-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailshake-com/conformance/mailshake-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailshake-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailshake-com/llms/mailshake-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailshake-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailshake-com/well-known/mailshake-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailshake-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailshake-com/hosts/mailshake-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailshake-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailshake-com/vendors/mailshake-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailshake-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/mailshake-com/packages/mailshake-com-packages.yml
  title: ''
  type: SDKs
  url: packages/mailshake-com-packages.yml
- group: build
  href: https://artifacts.apis.io/mailshake-com/packages/mailshake-com-packages.yml
  title: ''
  type: Packages
  url: packages/mailshake-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailshake.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://mailshake.com/signup/
- group: auth
  title: ''
  type: Security
  url: https://mailshake.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailshake.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://mailshake.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://mailshake.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mailshake.com/article/320-getting-started-with-mailshake
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailshake
- group: auth
  href: https://artifacts.apis.io/mailshake-com/scopes/mailshake-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mailshake-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mailshake-com/authentication/mailshake-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailshake-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailshake-com/security/mailshake-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailshake-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailshake-com/security/mailshake-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailshake-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailshake.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.mailshake.com/v2/index.html
created: '2026-12-02'
description: Mailshake provides an AI‑powered sales engagement platform that helps businesses automate and scale outbound outreach via email, phone, and social channels. Users can build multi‑step cadences, track replies, and integrate with CRM tools, all through a RESTful API that supports campaign creation, contact management, and analytics. The service emphasizes ease of use, allowing teams to launch outreach sequences in minutes without deep technical setup. Beyond the REST API documented at api-docs.mailshake.com, Mailshake runs an official remote MCP server at https://api.mailshake.com/mcp that AI assistants connect to through an OAuth sign-in.
image: https://assets.mailshake.com/wp-content/uploads/2021/09/26111638/home-social-facebook.png
json_schemas:
- name: AddRecipientsResult
  property_count: 4
  slug: mailshake-com-add-recipients-result
- name: CampaignStats
  property_count: 9
  slug: mailshake-com-campaign-stats
- name: CampaignsReadinessCheckRequest
  property_count: 6
  slug: mailshake-com-campaigns-readiness-check-request
- name: ClickList
  property_count: 2
  slug: mailshake-com-click-list
- name: CreatedLeads
  property_count: 5
  slug: mailshake-com-created-leads
- name: LeadAssignment
  property_count: 4
  slug: mailshake-com-lead-assignment
- name: LeadList
  property_count: 2
  slug: mailshake-com-lead-list
- name: LeadNote
  property_count: 8
  slug: mailshake-com-lead-note
- name: Lead
  property_count: 11
  slug: mailshake-com-lead
- name: LeadsAssignRequest
  property_count: 4
  slug: mailshake-com-leads-assign-request
- name: LeadsCloseRequest
  property_count: 6
  slug: mailshake-com-leads-close-request
- name: MeResponse
  property_count: 1
  slug: mailshake-com-me-response
- name: OpenList
  property_count: 2
  slug: mailshake-com-open-list
- name: PushCreateRequest
  property_count: 6
  slug: mailshake-com-push-create-request
- name: ReadinessCheck
  property_count: 11
  slug: mailshake-com-readiness-check
- name: Recipient
  property_count: 10
  slug: mailshake-com-recipient
- name: RecipientsAddRequest
  property_count: 8
  slug: mailshake-com-recipients-add-request
- name: RecipientsPauseRequest
  property_count: 2
  slug: mailshake-com-recipients-pause-request
- name: RecipientsRemoveRequest
  property_count: 2
  slug: mailshake-com-recipients-remove-request
- name: RecipientsUnpauseRequest
  property_count: 2
  slug: mailshake-com-recipients-unpause-request
- name: RepliesCreateDraftRequest
  property_count: 4
  slug: mailshake-com-replies-create-draft-request
- name: RepliesSendRequest
  property_count: 1
  slug: mailshake-com-replies-send-request
- name: ReplyDraft
  property_count: 5
  slug: mailshake-com-reply-draft
- name: ReplyList
  property_count: 2
  slug: mailshake-com-reply-list
- name: ReplySent
  property_count: 5
  slug: mailshake-com-reply-sent
- name: ReplySummaries
  property_count: 2
  slug: mailshake-com-reply-summaries
- name: ReplyThread
  property_count: 4
  slug: mailshake-com-reply-thread
- name: SenderHealth
  property_count: 17
  slug: mailshake-com-sender-health
- name: SenderStats
  property_count: 12
  slug: mailshake-com-sender-stats
- name: SentMessageList
  property_count: 2
  slug: mailshake-com-sent-message-list
- name: TaskList
  property_count: 2
  slug: mailshake-com-task-list
- name: TaskUpdateResult
  property_count: 1
  slug: mailshake-com-task-update-result
- name: TasksUpdateRequest
  property_count: 8
  slug: mailshake-com-tasks-update-request
- name: TokenRequest
  property_count: 6
  slug: mailshake-com-token-request
- name: TokenResponse
  property_count: 5
  slug: mailshake-com-token-response
- name: UnsubscribesListResponse
  property_count: 2
  slug: mailshake-com-unsubscribes-list-response
- name: UnsubscribesRemoveRequest
  property_count: 2
  slug: mailshake-com-unsubscribes-remove-request
- name: UnsubscribesRemoveResponse
  property_count: 2
  slug: mailshake-com-unsubscribes-remove-response
- name: UserList
  property_count: 2
  slug: mailshake-com-user-list
jsonld:
- class_count: 120
  name: Mailshake Com Context
  property_count: 273
  slug: mailshake-com-context
layout: provider
mcp_servers:
- description: MCP server; 40 tools listed. A candidate, not confirmed as published by the provider.
  name: Mailshake MCP Server
  slug: mailshake-com-mcp-yml
modified: '2026-12-06'
name: Mailshake
nav: Providers
network: true
overview: 'Mailshake publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Activity API, Auth API, Campaigns API, and 9 more. Tagged areas include Company, Sales, Outreach, Automation, and Email.


  The Mailshake catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mailshake''s developer surface includes signup flow, pricing, engineering blog, getting-started guide, authentication, documentation, and 25 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Mailshake API Rules
  rule_count: 74
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 14
  slug: mailshake-com-rules
scopes:
- name: Mailshake Scopes
  scope_count: 16
  slug: mailshake-com-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailshake-com/mailshake-com-2026-12-08T225812.png
security:
- kind: authentication
  name: Mailshake Authentication
  slug: mailshake-com-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Mailshake Domain Security
  slug: mailshake-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mailshake Vulnerability Disclosure
  slug: mailshake-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: mailshake-com
tags:
- Company
- Sales
- Outreach
- Automation
- Email
website: https://mailshake.com
---
