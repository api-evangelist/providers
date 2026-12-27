---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: WASync Agentic Access
  operation_count: 21
  slug: wasync-app-agentic-access
  summary_line: 21 operations · 11 acting
api_count: 1
apis:
- baseURL: https://developers.wasync.app/api/v1
  baseurl_source: declared
  description: Slot quota and connection health for the token's workspace — check before provisioning another connection.
  name: WASync Account API
  slug: wasync-app-account-api
- baseURL: https://developers.wasync.app/api/v1
  baseurl_source: declared
  description: Discover and manage the WhatsApp connections an access token may use.
  name: WASync Connections API
  slug: wasync-app-connections-api
- baseURL: https://developers.wasync.app/api/v1
  baseurl_source: declared
  description: Read recent messages and send WhatsApp messages (text, images, video, audio/voice notes, documents).
  name: WASync Messages API
  slug: wasync-app-messages-api
- baseURL: https://developers.wasync.app/api/v1
  baseurl_source: declared
  description: Aggregates for BI tools (Looker Studio, Power BI, spreadsheets) — the same numbers as the Reports page in the app.
  name: WASync Reports API
  slug: wasync-app-reports-api
- baseURL: https://developers.wasync.app/api/v1
  baseurl_source: declared
  description: Point WASync at your endpoint and manage the signing secret. Self-service — no app, no consent step.
  name: WASync Webhook API
  slug: wasync-app-webhook-api
artifact_total: 23
asyncapis:
- description: ''
  name: Wasync App Webhooks
  slug: wasync-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/wasync-app/capabilities/wasync-app-capability-edges.yml
  title: WASync Business Capability Map
  type: CapabilityMap
  url: capabilities/wasync-app-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wasync.app/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wasync.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wasync.app/docs/api-reference
- group: agent
  href: https://artifacts.apis.io/wasync-app/agentic-access/wasync-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wasync-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wasync-app/plans/wasync-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wasync-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wasync-app/rules/wasync-app-rules.yml
  title: ''
  type: Spectral
  url: rules/wasync-app-rules.yml
- group: design
  href: https://artifacts.apis.io/wasync-app/json-ld/wasync-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wasync-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/wasync-app/vocabulary/wasync-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wasync-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wasync-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wasync-app/asyncapi/wasync-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wasync-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wasync-app/data-model/wasync-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wasync-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wasync-app/changelog/wasync-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wasync-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/wasync-app/conventions/wasync-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wasync-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/wasync-app/conventions/wasync-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wasync-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wasync-app/authentication/wasync-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wasync-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/wasync-app/errors/wasync-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wasync-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wasync-app/conformance/wasync-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wasync-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wasync-app/llms/wasync-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wasync-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/wasync-app/mcp/wasync-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wasync-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wasync-app/well-known/wasync-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wasync-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/wasync-app/hosts/wasync-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wasync-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/wasync-app/vendors/wasync-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wasync-app-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wasync-app
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.wasync.app/docs/changelog
- group: auth
  href: https://artifacts.apis.io/wasync-app/scopes/wasync-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wasync-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/wasync-app/security/wasync-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wasync-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wasync.app/
- group: operate
  title: ''
  type: Support
  url: https://wasync.app/contact
- group: company
  title: ''
  type: Blog
  url: https://wasync.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://wasync.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wasync.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wasync.app/privacy
created: '2026-11-28'
description: WASync provides WhatsApp integration for Bitrix24 and Pipedrive CRMs, enabling businesses to manage WhatsApp conversations directly within their CRM platform. Founded in 2017 by Bitrix24 integration experts, the company offers features such as QR code connection, official WhatsApp Business API usage, AI‑driven messaging, and multi‑language support. It serves customers worldwide with a focus on seamless communication, GDPR compliance, and flexible pricing plans.
image: https://wasync.app/opengraph-image
json_schemas:
- name: AccountResponse
  property_count: 2
  slug: wasync-app-account-response
- name: AgentReportResponse
  property_count: 4
  slug: wasync-app-agent-report-response
- name: ConnectionDetailResponse
  property_count: 1
  slug: wasync-app-connection-detail-response
- name: CreateConnectionRequest
  property_count: 3
  slug: wasync-app-create-connection-request
- name: SendMessageRequest
  property_count: 5
  slug: wasync-app-send-message-request
- name: SendMessageResponse
  property_count: 0
  slug: wasync-app-send-message-response
jsonld:
- class_count: 33
  name: Wasync App Context
  property_count: 75
  slug: wasync-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at cloudapi.wasync.app requiring OAuth.
  name: WASync MCP Server
  slug: wasync-app-mcp-yml
modified: '2026-11-28'
name: WASync
nav: Providers
network: true
overview: 'WASync publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Connections API, Messages API, and 2 more. Tagged areas include Company, WhatsApp, CRM, Integration, and Bitrix24.


  The WASync catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WASync''s developer surface includes getting-started guide, documentation, API reference, changelog, authentication, support, engineering blog, and 26 more developer resources.'
plans:
- name: WASync Plans Pricing
  plan_count: 3
  slug: wasync-app-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: WASync API Rules
  rule_count: 74
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 5
  slug: wasync-app-rules
scopes:
- name: WASync Scopes
  scope_count: 4
  slug: wasync-app-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 53.4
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
    base: 52.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.45
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WASync Authentication
  slug: wasync-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: WASync Domain Security
  slug: wasync-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: wasync-app-configure-webhook
  slug: wasync-app-configure-webhook
  url: https://artifacts.apis.io/wasync-app/skills/wasync-app-configure-webhook.md
- name: wasync-app-create-and-check-connection
  slug: wasync-app-create-and-check-connection
  url: https://artifacts.apis.io/wasync-app/skills/wasync-app-create-and-check-connection.md
- name: wasync-app-messages-send-and-list
  slug: wasync-app-messages-send-and-list
  url: https://artifacts.apis.io/wasync-app/skills/wasync-app-messages-send-and-list.md
slug: wasync-app
tags:
- Company
- WhatsApp
- CRM
- Integration
- Bitrix24
- Pipedrive
website: https://wasync.app/
---
