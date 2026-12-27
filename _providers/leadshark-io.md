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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://apex.leadshark.io
  baseurl_source: declared
  description: REST API for LinkedIn enrichment, post-engagement automations and templates, scheduled posting to LinkedIn and X, engagement (comment, react, reply), lead pages and tracked links, signals, leads, book
  name: LeadShark API
  slug: leadshark-api
- description: 'Hosted remote Model Context Protocol server that lets AI agents manage LeadShark automations, scheduled posts, Company Pages, search, signals, enrichment, outreach and lead pages; signs in with OAuth '
  name: LeadShark Apex MCP Server
  slug: apex-mcp
artifact_total: 20
asyncapis:
- description: ''
  name: Leadshark Io Webhooks
  slug: leadshark-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/leadshark-io/rate-limits/leadshark-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadshark-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leadshark-io/plans/leadshark-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadshark-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadshark-io/rules/leadshark-io-rules.yml
  title: ''
  type: Spectral
  url: rules/leadshark-io-rules.yml
- group: design
  href: https://artifacts.apis.io/leadshark-io/json-ld/leadshark-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadshark-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadshark-io/vocabulary/leadshark-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadshark-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leadshark-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadshark-io/asyncapi/leadshark-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leadshark-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/leadshark-io/data-model/leadshark-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadshark-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadshark-io/conventions/leadshark-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadshark-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/leadshark-io/authentication/leadshark-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadshark-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leadshark-io/scopes/leadshark-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leadshark-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.leadshark.io/docs/api
- group: design
  href: https://artifacts.apis.io/leadshark-io/lifecycle/leadshark-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leadshark-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leadshark-io/errors/leadshark-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadshark-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/leadshark-io/conformance/leadshark-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadshark-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadshark-io/llms/leadshark-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadshark-io-llms.txt
- group: build
  href: https://artifacts.apis.io/leadshark-io/mcp/leadshark-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/leadshark-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/leadshark-io/mcp/leadshark-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadshark-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadshark-io/well-known/leadshark-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadshark-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadshark-io/hosts/leadshark-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leadshark-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/leadshark-io/integrations/leadshark-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/leadshark-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/leadshark-io/vendors/leadshark-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leadshark-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/leadshark-io/packages/leadshark-io-packages.yml
  title: ''
  type: SDKs
  url: packages/leadshark-io-packages.yml
- group: build
  href: https://artifacts.apis.io/leadshark-io/packages/leadshark-io-packages.yml
  title: ''
  type: Packages
  url: packages/leadshark-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/leadshark-io/security/leadshark-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadshark-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leadshark.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.leadshark.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.leadshark.io/docs/api
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.leadshark.io/
- group: company
  title: ''
  type: Blog
  url: https://www.leadshark.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leadshark.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://apex.leadshark.io/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadshark.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadshark.io/privacy
- group: company
  title: ''
  type: About
  url: https://www.leadshark.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.leadshark.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://www.leadshark.io/mcp
  - status: 401
    url: https://apex.leadshark.io/mcp
  - status: 200
    url: https://leadshark.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'LeadShark (LeadShark OÜ, Tallinn, Estonia) is an inbound-first LinkedIn and X lead magnet platform: it turns comments on your own posts into replies, DMs and connection requests from templates you write, tracks resource link clicks, captures emails on gated lead pages, syncs leads to Kit and Beehiiv, and schedules posts with automations attached. Developers reach it through the LeadShark REST API (x-api-key, base https://apex.leadshark.io), outbound webhooks, and the hosted Apex MCP server at https://apex.leadshark.io/mcp for Claude, ChatGPT, Cursor and Grok.'
image: https://www.leadshark.io/og/home.jpg
json_schemas:
- name: GetApiV1PagesIdEmailsResponse
  property_count: 10
  slug: leadshark-io-get-api-v1-pages-id-emails-response
- name: GetApiV1PagesIdResponsesResponse
  property_count: 10
  slug: leadshark-io-get-api-v1-pages-id-responses-response
- name: PostApiV1OutreachCampaignsRequest
  property_count: 5
  slug: leadshark-io-post-api-v1-outreach-campaigns-request
- name: PostApiV1OutreachCampaignsResponse
  property_count: 3
  slug: leadshark-io-post-api-v1-outreach-campaigns-response
- name: PostApiV1WebhooksRequest
  property_count: 3
  slug: leadshark-io-post-api-v1-webhooks-request
- name: PutApiAutomationsIdRequest
  property_count: 20
  slug: leadshark-io-put-api-automations-id-request
jsonld:
- class_count: 41
  name: Leadshark Io Context
  property_count: 62
  slug: leadshark-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at apex.leadshark.io over streamable HTTP requiring OAuth; 62 tools listed.
  name: LeadShark Apex MCP
  slug: leadshark-apex-mcp
modified: '2026-12-25'
name: LeadShark
nav: Providers
network: true
overview: 'LeadShark is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LinkedIn, Lead Generation, Social Media Automation, and MCP.


  The LeadShark catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LeadShark''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: LeadShark Plans Pricing
  plan_count: 5
  slug: leadshark-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 10
  name: LeadShark Rate Limits
  slug: leadshark-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: LeadShark API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: leadshark-io-rules
scopes:
- name: LeadShark Scopes
  scope_count: 2
  slug: leadshark-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 48.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.95
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LeadShark Authentication
  slug: leadshark-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LeadShark Domain Security
  slug: leadshark-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: leadshark-io-automate-post-comment-to-dm
  slug: leadshark-io-automate-post-comment-to-dm
  url: https://artifacts.apis.io/leadshark-io/skills/leadshark-io-automate-post-comment-to-dm.md
- name: leadshark-io-schedule-post-with-lead-page
  slug: leadshark-io-schedule-post-with-lead-page
  url: https://artifacts.apis.io/leadshark-io/skills/leadshark-io-schedule-post-with-lead-page.md
- name: leadshark-io-subscribe-webhooks
  slug: leadshark-io-subscribe-webhooks
  url: https://artifacts.apis.io/leadshark-io/skills/leadshark-io-subscribe-webhooks.md
slug: leadshark-io
tags:
- Company
- LinkedIn
- Lead Generation
- Social Media Automation
- MCP
- Marketing Automation
- Webhook
website: https://www.leadshark.io/
---
