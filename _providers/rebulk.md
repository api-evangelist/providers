---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 2
  name: Rebulk Agentic Access
  operation_count: 67
  slug: rebulk-agentic-access
  summary_line: 67 operations · 41 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server for the Rebulk application, advertised by the OAuth protected-resource metadata on app.rebulk.com and protected by OAuth 2.0 authorization code with PKCE (scope mc
  name: Rebulk MCP Server
  slug: mcp-server
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Threshold alert rules on a railcar or storage container
  name: Rebulk Alert Rules API
  slug: rebulk-alert-rules-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Session lifecycle for native/API clients
  name: Rebulk Authentication API
  slug: rebulk-authentication-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: blueprint.rebulk.com companion app
  name: Rebulk Blueprint API
  slug: rebulk-blueprint-api
- baseURL: https://rebulk.com
  baseurl_source: declared
  description: Reading the site.
  name: Rebulk Content API
  slug: rebulk-content-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Exact provider/customer snapshot and webhook boundary
  name: Rebulk Customer Portal API
  slug: rebulk-customer-portal-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Historical delivery-detection records (read-only)
  name: Rebulk Deliveries API
  slug: rebulk-deliveries-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: This document, rendered
  name: Rebulk Docs API
  slug: rebulk-docs-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Machine-to-machine receivers (truck scale, email, WhatsApp, QuickBooks)
  name: Rebulk Ingest API
  slug: rebulk-ingest-api
- baseURL: https://rebulk.com
  baseurl_source: declared
  description: Reaching the Rebulk team.
  name: Rebulk Lead intake API
  slug: rebulk-lead-intake-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Bulk material catalog (density, pricing)
  name: Rebulk Materials API
  slug: rebulk-materials-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Per-user and admin-managed notification recipients
  name: Rebulk Notifications API
  slug: rebulk-notifications-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: APNs device-token registration for the mobile app
  name: Rebulk Push Devices API
  slug: rebulk-push-devices-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Public capability and feature-flag discovery
  name: Rebulk Reference API
  slug: rebulk-reference-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Transload sites
  name: Rebulk Sites API
  slug: rebulk-sites-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Daily consumption / outtake ledger
  name: Rebulk Usage API
  slug: rebulk-usage-api
- baseURL: https://transload.rebulk.com/api/v1
  baseurl_source: declared
  description: Webhook subscriptions and their delivery log
  name: Rebulk Webhooks API
  slug: rebulk-webhooks-api
artifact_total: 42
common:
- group: agent
  href: https://artifacts.apis.io/rebulk/mcp/rebulk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rebulk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rebulk/agentic-access/rebulk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rebulk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rebulk/rate-limits/rebulk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rebulk-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/rebulk/rate-limits/rebulk-agent-surface-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rebulk-agent-surface-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rebulk/rules/rebulk-rules.yml
  title: ''
  type: Spectral
  url: rules/rebulk-rules.yml
- group: design
  href: https://artifacts.apis.io/rebulk/json-ld/rebulk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rebulk-context.jsonld
- group: design
  href: https://artifacts.apis.io/rebulk/vocabulary/rebulk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rebulk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rebulk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rebulk/data-model/rebulk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rebulk-data-model.yml
- group: design
  href: https://artifacts.apis.io/rebulk/conventions/rebulk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rebulk-conventions.yml
- group: design
  href: https://artifacts.apis.io/rebulk/conventions/rebulk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rebulk-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rebulk/scopes/rebulk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rebulk-scopes.yml
- group: design
  href: https://artifacts.apis.io/rebulk/lifecycle/rebulk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rebulk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rebulk/errors/rebulk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rebulk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rebulk/conformance/rebulk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rebulk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rebulk/llms/rebulk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rebulk-llms.txt
- group: agent
  href: https://artifacts.apis.io/rebulk/well-known/rebulk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebulk-well-known.yml
- group: other
  href: https://artifacts.apis.io/rebulk/hosts/rebulk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rebulk-hosts.yml
- group: build
  href: https://artifacts.apis.io/rebulk/integrations/rebulk-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rebulk-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rebulk/vendors/rebulk-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rebulk-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://rebulk.com/security
- group: auth
  href: https://artifacts.apis.io/rebulk/authentication/rebulk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rebulk-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://rebulk.com/
- group: auth
  href: https://artifacts.apis.io/rebulk/security/rebulk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rebulk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rebulk/security/rebulk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebulk-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rebulk.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rebulk.com/quick-start/
- group: company
  title: ''
  type: Blog
  url: https://rebulk.com/blog
- group: operate
  title: ''
  type: Support
  url: https://rebulk.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rebulk
- group: build
  title: ''
  type: Integrations
  url: https://rebulk.com/integrations/software
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rebulk.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rebulk.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rebulk.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://rebulk.com/terms
created: '2026-12-23'
description: 'Rebulk is a Kansas City company, backed by Y Combinator, that builds the operating system for rail and bulk operations: transload, yard management, industrial switching, railroad operations, trucking TMS, railcar maintenance, track and trace, scale software and bulk inventory scanning on one operating record. It publishes a REST API for its rail and transload platform with webhooks and machine-to-machine ingest receivers, an OpenAPI-described agent surface for rebulk.com (Markdown pages, llms.txt and public lead intake), and an OAuth-protected MCP server.'
image: https://rebulk.com/og/image?v=6&path=%2F&title=AI-native+software+for+managing+rail+and+bulk.&description=Railcars%2C+trucks%2C+inventory%2C+and+billing+on+one+record%2C+from+the+shipper+to+the+railroad+to+the+terminal.&template=brand&eyebrow=The+Rebulk+Platform
json_schemas:
- name: AlertRuleInput
  property_count: 7
  slug: rebulk-alert-rule-input
- name: AlertRule
  property_count: 12
  slug: rebulk-alert-rule
- name: CustomerPortalSnapshot
  property_count: 7
  slug: rebulk-customer-portal-snapshot
- name: CustomerPortalWebhook
  property_count: 7
  slug: rebulk-customer-portal-webhook
- name: EarlyAccessRequest
  property_count: 4
  slug: rebulk-early-access-request
- name: FacilityLeadRequest
  property_count: 15
  slug: rebulk-facility-lead-request
- name: LeadAccepted
  property_count: 1
  slug: rebulk-lead-accepted
- name: PlannerLeadRequest
  property_count: 10
  slug: rebulk-planner-lead-request
- name: ScaleEventInput
  property_count: 15
  slug: rebulk-scale-event-input
- name: Site
  property_count: 18
  slug: rebulk-site
- name: TerminalLeadRequest
  property_count: 6
  slug: rebulk-terminal-lead-request
jsonld:
- class_count: 29
  name: Rebulk Context
  property_count: 115
  slug: rebulk-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.rebulk.com requiring OAuth.
  name: Rebulk MCP Server
  slug: rebulk-mcp-server
modified: '2026-12-23'
name: Rebulk
nav: Providers
network: true
overview: 'Rebulk publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Alert Rules API, Authentication API, Blueprint API, and 14 more. Tagged areas include Company, Rail, Logistics, Transload, and Bulk Materials.


  The Rebulk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rebulk''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 30 more developer resources.'
plans:
- name: Rebulk Plans Pricing
  plan_count: 0
  slug: rebulk-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Rebulk Agent Surface Rate Limits
  slug: rebulk-agent-surface-rate-limits
- limit_count: 3
  name: Rebulk Rate Limits
  slug: rebulk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Rebulk API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 8
  slug: rebulk-rules
scopes:
- name: Rebulk Scopes
  scope_count: 1
  slug: rebulk-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.04
      facet: regulatory
      mean: 15.1
      score: 48.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.79
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rebulk Authentication
  slug: rebulk-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Rebulk Domain Security
  slug: rebulk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rebulk Vulnerability Disclosure
  slug: rebulk-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: rebulk-manage-site-webhooks
  slug: rebulk-manage-site-webhooks
  url: https://artifacts.apis.io/rebulk/skills/rebulk-manage-site-webhooks.md
- name: rebulk-request-a-demo
  slug: rebulk-request-a-demo
  url: https://artifacts.apis.io/rebulk/skills/rebulk-request-a-demo.md
- name: rebulk-submit-scale-events
  slug: rebulk-submit-scale-events
  url: https://artifacts.apis.io/rebulk/skills/rebulk-submit-scale-events.md
slug: rebulk
tags:
- Company
- Rail
- Logistics
- Transload
- Bulk Materials
- Supply Chain
- Inventory
- Y Combinator
- MCP
website: https://rebulk.com/
---
