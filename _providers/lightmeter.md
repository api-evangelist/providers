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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 113
  human_in_the_loop: 8
  name: Lightmeter Agentic Access
  operation_count: 228
  slug: lightmeter-agentic-access
  summary_line: 228 operations · 113 acting · 8 human-in-the-loop
api_count: 12
apis:
- description: Read workspace domain and mailbox inventory, health and campaign distribution (documented in prose; no machine-readable contract published).
  name: Lightmeter Infrastructure API
  slug: infrastructure
- description: Review and accept an issued agreement via its private invitation capability, recover uncertain results and download the retained PDF (documented in prose; no machine-readable contract published).
  name: Lightmeter Customer Agreement API
  slug: customer-agreement
- description: Remote MCP server for AI agents, documented at docs.lightmeter.io/mcp.html, OAuth 2.1 via auth.lightmeter.io.
  name: Lightmeter MCP Server
  slug: mcp
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Attention API from Lightmeter, for attention.
  name: Lightmeter Attention API
  slug: lightmeter-attention-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Billing API from Lightmeter, for billing.
  name: Lightmeter Billing API
  slug: lightmeter-billing-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Blocklists API from Lightmeter, for blocklists.
  name: Lightmeter Blocklists API
  slug: lightmeter-blocklists-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: Campaign totals, date-grained trends, and sequence-email performance
  name: Lightmeter Campaign Analytics API
  slug: lightmeter-campaign-analytics-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Campaigns API from Lightmeter, for campaigns.
  name: Lightmeter Campaigns API
  slug: lightmeter-campaigns-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Creative API from Lightmeter, for creative.
  name: Lightmeter Creative API
  slug: lightmeter-creative-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Crm Integration API from Lightmeter, for crm integration.
  name: Lightmeter Crm Integration API
  slug: lightmeter-crm-integration-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: Lead-level analytics and activity for a campaign
  name: Lightmeter Lead Analytics API
  slug: lightmeter-lead-analytics-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Leads API from Lightmeter, for leads.
  name: Lightmeter Leads API
  slug: lightmeter-leads-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Lens API from Lightmeter, for lens.
  name: Lightmeter Lens API
  slug: lightmeter-lens-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: Organization-wide analytics rollups
  name: Lightmeter Organization Analytics API
  slug: lightmeter-organization-analytics-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Qualification API from Lightmeter, for qualification.
  name: Lightmeter Qualification API
  slug: lightmeter-qualification-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: Workspace report read models
  name: Lightmeter Reports API
  slug: lightmeter-reports-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Sending Status API from Lightmeter, for sending status.
  name: Lightmeter Sending Status API
  slug: lightmeter-sending-status-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Settings API from Lightmeter, for settings.
  name: Lightmeter Settings API
  slug: lightmeter-settings-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: The Slack Integration API from Lightmeter, for slack integration.
  name: Lightmeter Slack Integration API
  slug: lightmeter-slack-integration-api
- baseURL: https://beam.lightmeter.io
  baseurl_source: declared
  description: Unibox thread operations.
  name: Lightmeter Unibox API
  slug: lightmeter-unibox-api
artifact_total: 64
common:
- group: agent
  href: https://artifacts.apis.io/lightmeter/agentic-access/lightmeter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightmeter-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lightmeter/rate-limits/lightmeter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightmeter-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lightmeter/rules/lightmeter-rules.yml
  title: ''
  type: Spectral
  url: rules/lightmeter-rules.yml
- group: design
  href: https://artifacts.apis.io/lightmeter/json-ld/lightmeter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightmeter-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightmeter/vocabulary/lightmeter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lightmeter-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lightmeter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lightmeter/data-model/lightmeter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightmeter-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lightmeter/changelog/lightmeter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightmeter-changelog.yml
- group: design
  href: https://artifacts.apis.io/lightmeter/conventions/lightmeter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lightmeter-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightmeter/conventions/lightmeter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightmeter-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lightmeter/scopes/lightmeter-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lightmeter-scopes.yml
- group: operate
  href: https://artifacts.apis.io/lightmeter/lifecycle/lightmeter-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lightmeter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lightmeter/lifecycle/lightmeter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightmeter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lightmeter/errors/lightmeter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightmeter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightmeter/conformance/lightmeter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightmeter-conformance.yml
- group: other
  href: https://artifacts.apis.io/lightmeter/overlays/lightmeter-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightmeter-analytics-overlay.yaml
- group: build
  href: https://artifacts.apis.io/lightmeter/mcp/lightmeter-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lightmeter-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lightmeter/mcp/lightmeter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightmeter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightmeter/well-known/lightmeter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightmeter-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightmeter/hosts/lightmeter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lightmeter-hosts.yml
- group: build
  href: https://artifacts.apis.io/lightmeter/integrations/lightmeter-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lightmeter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lightmeter/vendors/lightmeter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lightmeter-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lightmeter/authentication/lightmeter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightmeter-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lightmeter.io/
- group: auth
  href: https://artifacts.apis.io/lightmeter/security/lightmeter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightmeter-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightmeter.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lightmeter.io/api.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lightmeter.io/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://lightmeter.io/blog/
- group: company
  title: ''
  type: About
  url: https://lightmeter.io/about-us/
- group: start
  title: ''
  type: Login
  url: https://beam.lightmeter.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lightmeter.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightmeter.io/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lightmeter
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/lightmeter
created: '2026-12-23'
description: Lightmeter (Lightmeter Ltd.) is a Y Combinator-backed managed sales email delivery network for cold outreach. It runs turn-key outreach infrastructure independent of Google, Microsoft and SendGrid, built on its own mailserver product, isolating sales sending from office email and managing deliverability for B2B startups, marketplaces and GTM agencies. Its campaign platform, Beam, is documented alongside public APIs for leads, campaigns, Unibox, analytics, infrastructure and workspace settings, plus an MCP server for AI agents.
image: https://lightmeter.io/wp-content/themes/lightmeter_2024/images/apple-touch-icon.png
json_schemas:
- name: Alert
  property_count: 15
  slug: lightmeter-alert
- name: BlocklistCSVApplyResult
  property_count: 6
  slug: lightmeter-blocklist-csvapply-result
- name: BlocklistListResult
  property_count: 5
  slug: lightmeter-blocklist-list-result
- name: BlocklistRemoveResult
  property_count: 4
  slug: lightmeter-blocklist-remove-result
- name: CampaignAnalytics
  property_count: 9
  slug: lightmeter-campaign-analytics
- name: CampaignAnalyticsTimeseries
  property_count: 9
  slug: lightmeter-campaign-analytics-timeseries
- name: CampaignDeliverabilityTrend
  property_count: 3
  slug: lightmeter-campaign-deliverability-trend
- name: CampaignDetail
  property_count: 24
  slug: lightmeter-campaign-detail
- name: CampaignListItem
  property_count: 14
  slug: lightmeter-campaign-list-item
- name: CampaignReplyEvidencePage
  property_count: 5
  slug: lightmeter-campaign-reply-evidence-page
- name: CampaignRequest
  property_count: 12
  slug: lightmeter-campaign-request
- name: CampaignResponse
  property_count: 16
  slug: lightmeter-campaign-response
- name: CampaignSendTimeline
  property_count: 18
  slug: lightmeter-campaign-send-timeline
- name: CampaignSenderIdentities
  property_count: 6
  slug: lightmeter-campaign-sender-identities
- name: CampaignSendingPools
  property_count: 10
  slug: lightmeter-campaign-sending-pools
- name: CampaignSequenceEmailAnalytics
  property_count: 5
  slug: lightmeter-campaign-sequence-email-analytics
- name: Config
  property_count: 8
  slug: lightmeter-config
- name: EmailAvailability
  property_count: 5
  slug: lightmeter-email-availability
- name: LeadImportApplyRequest
  property_count: 10
  slug: lightmeter-lead-import-apply-request
- name: LeadImportRequest
  property_count: 7
  slug: lightmeter-lead-import-request
- name: LeadImportResult
  property_count: 26
  slug: lightmeter-lead-import-result
- name: List
  property_count: 3
  slug: lightmeter-list
- name: Preview
  property_count: 14
  slug: lightmeter-preview
- name: ReplySnippetContentChunk
  property_count: 11
  slug: lightmeter-reply-snippet-content-chunk
- name: ScheduledInteractiveReply
  property_count: 19
  slug: lightmeter-scheduled-interactive-reply
- name: Selection
  property_count: 2
  slug: lightmeter-selection
- name: TimedReplyResult
  property_count: 0
  slug: lightmeter-timed-reply-result
- name: UniboxObservedMessageContent
  property_count: 10
  slug: lightmeter-unibox-observed-message-content
- name: UniboxThreadForwardRequest
  property_count: 8
  slug: lightmeter-unibox-thread-forward-request
- name: UniboxThreadSendRequest
  property_count: 25
  slug: lightmeter-unibox-thread-send-request
jsonld:
- class_count: 120
  name: Lightmeter Context
  property_count: 426
  slug: lightmeter-context
layout: provider
mcp_servers:
- description: Lightmeter's official remote MCP server. AI agents use it to work with Lightmeter accounts and outbound campaign workspaces, signing in with a regular Lightmeter login (no API key). The docs say every
  name: Lightmeter MCP Server
  slug: lightmeter-mcp-server
modified: '2026-12-23'
name: Lightmeter
nav: Providers
network: true
overview: 'Lightmeter publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Attention API, Billing API, Blocklists API, and 17 more. Tagged areas include Company, Email, Email Deliverability, Sales Outreach, and Cold Email.


  The Lightmeter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lightmeter''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, and 30 more developer resources.'
plans:
- name: Lightmeter Plans Pricing
  plan_count: 0
  slug: lightmeter-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Lightmeter Rate Limits
  slug: lightmeter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Lightmeter API Rules
  rule_count: 54
  severity_counts:
    error: 34
    hint: 0
    info: 6
    warn: 14
  slug: lightmeter-rules
scopes:
- name: Lightmeter Scopes
  scope_count: 2
  slug: lightmeter-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.16
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 32.0
    discoverability: 73.3
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 76.5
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
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lightmeter Authentication
  slug: lightmeter-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Lightmeter Domain Security
  slug: lightmeter-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: lightmeter-campaign-analytics
  slug: lightmeter-campaign-analytics
  url: https://artifacts.apis.io/lightmeter/skills/lightmeter-campaign-analytics.md
- name: lightmeter-campaign-lifecycle
  slug: lightmeter-campaign-lifecycle
  url: https://artifacts.apis.io/lightmeter/skills/lightmeter-campaign-lifecycle.md
- name: lightmeter-import-leads
  slug: lightmeter-import-leads
  url: https://artifacts.apis.io/lightmeter/skills/lightmeter-import-leads.md
- name: lightmeter-lead-qualification
  slug: lightmeter-lead-qualification
  url: https://artifacts.apis.io/lightmeter/skills/lightmeter-lead-qualification.md
- name: lightmeter-unibox-reply
  slug: lightmeter-unibox-reply
  url: https://artifacts.apis.io/lightmeter/skills/lightmeter-unibox-reply.md
slug: lightmeter
tags:
- Company
- Email
- Email Deliverability
- Sales Outreach
- Cold Email
- Sales Engagement
- MCP
website: https://lightmeter.io/
---
