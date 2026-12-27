---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Passlet Agentic Access
  operation_count: 44
  slug: passlet-io-agentic-access
  summary_line: 44 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets AI assistants (Claude, ChatGPT and other MCP clients) design and publish Apple Wallet and Google Wallet pass templates, issue, update and void passes, an
  name: Passlet MCP Server
  slug: passlet-mcp-server
- baseURL: https://api.passlet.io
  baseurl_source: declared
  description: The connection API from Passlet, for connection.
  name: Passlet Connection API
  slug: passlet-io-connection-api
- baseURL: https://api.passlet.io
  baseurl_source: declared
  description: The passes API from Passlet, for passes.
  name: Passlet Passes API
  slug: passlet-io-passes-api
- baseURL: https://api.passlet.io
  baseurl_source: declared
  description: The projects API from Passlet, for projects.
  name: Passlet Projects API
  slug: passlet-io-projects-api
- baseURL: https://api.passlet.io
  baseurl_source: declared
  description: The scans API from Passlet, for scans.
  name: Passlet Scans API
  slug: passlet-io-scans-api
- baseURL: https://api.passlet.io
  baseurl_source: declared
  description: The template-versions API from Passlet, for template-versions.
  name: Passlet Template Versions API
  slug: passlet-io-template-versions-api
- baseURL: https://api.passlet.io
  baseurl_source: declared
  description: The templates API from Passlet, for templates.
  name: Passlet Templates API
  slug: passlet-io-templates-api
- baseURL: https://api.passlet.io
  baseurl_source: declared
  description: The webhook-events API from Passlet, for webhook-events.
  name: Passlet Webhook Events API
  slug: passlet-io-webhook-events-api
- baseURL: https://api.passlet.io
  baseurl_source: declared
  description: The webhooks API from Passlet, for webhooks.
  name: Passlet Webhooks API
  slug: passlet-io-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Passlet Io Webhooks
  slug: passlet-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/passlet-io/agentic-access/passlet-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/passlet-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/passlet-io/rate-limits/passlet-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/passlet-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/passlet-io/plans/passlet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/passlet-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/rules/passlet-io-rules.yml
  title: ''
  type: Spectral
  url: rules/passlet-io-rules.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/json-ld/passlet-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/passlet-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/passlet-io/vocabulary/passlet-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/passlet-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/passlet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/asyncapi/passlet-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/passlet-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/data-model/passlet-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/passlet-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/passlet-io/changelog/passlet-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/passlet-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/conventions/passlet-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/passlet-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/conventions/passlet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/passlet-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/passlet-io/scopes/passlet-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/passlet-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/passlet-io/lifecycle/passlet-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/passlet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/lifecycle/passlet-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/passlet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/errors/passlet-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/passlet-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/passlet-io/conformance/passlet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/passlet-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/passlet-io/llms/passlet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passlet-io-llms.txt
- group: other
  href: https://artifacts.apis.io/passlet-io/a2a/passlet-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/passlet-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/passlet-io/mcp/passlet-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/passlet-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/passlet-io/mcp/passlet-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/passlet-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/passlet-io/well-known/passlet-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/passlet-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/passlet-io/hosts/passlet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/passlet-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/passlet-io/integrations/passlet-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/passlet-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/passlet-io/vendors/passlet-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/passlet-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/passlet-io/packages/passlet-io-packages.yml
  title: ''
  type: SDKs
  url: packages/passlet-io-packages.yml
- group: build
  href: https://artifacts.apis.io/passlet-io/packages/passlet-io-packages.yml
  title: ''
  type: Packages
  url: packages/passlet-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/passlet-io/authentication/passlet-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/passlet-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/passlet-io/security/passlet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passlet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.passlet.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.passlet.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.passlet.io/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.passlet.io/getting-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.passlet.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.passlet.io/devkit#pricing
- group: company
  title: ''
  type: Blog
  url: https://www.passlet.io/articles
- group: operate
  title: ''
  type: Support
  url: https://www.passlet.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/passlet
- group: start
  title: ''
  type: SignUp
  url: https://app.passlet.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.passlet.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.passlet.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.passlet.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.passlet.io/privacy-policy
created: '2026-12-25'
description: Passlet is a platform for designing, issuing and managing Apple Wallet and Google Wallet passes. Passlet DevKit offers a template designer, a console and a public REST API (api.passlet.io) with scoped plt_ access tokens, signed webhooks and a Zapier integration for issuing, updating, emailing, notifying, scanning and voiding passes; Passlet Loyalty provides digital stamp cards, coupons, points and gift cards. A remote, OAuth-protected MCP server at mcp.passlet.io lets AI assistants such as Claude and ChatGPT design templates and manage passes.
image: https://cdn.prod.website-files.com/6adb49d62fe8517934dd6b19/6aeb43f6856fe01f4389bf59_passlet-og-share-v2-1200x630.png
json_schemas:
- name: ListPassEmailsResponse
  property_count: 1
  slug: passlet-io-list-pass-emails-response
- name: ListPassNotificationBroadcastsResponse
  property_count: 6
  slug: passlet-io-list-pass-notification-broadcasts-response
- name: ListPassNotificationsResponse
  property_count: 6
  slug: passlet-io-list-pass-notifications-response
- name: PublicCreateBatchPassesResponse
  property_count: 4
  slug: passlet-io-public-create-batch-passes-response
- name: PublicCreatePassResponse
  property_count: 18
  slug: passlet-io-public-create-pass-response
- name: PublicListPassesResponse
  property_count: 6
  slug: passlet-io-public-list-passes-response
jsonld:
- class_count: 46
  name: Passlet Io Context
  property_count: 86
  slug: passlet-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.passlet.io over streamable HTTP requiring OAuth; 35 tools listed.
  name: Passlet
  slug: passlet
modified: '2026-12-25'
name: Passlet
nav: Providers
network: true
overview: 'Passlet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Connection API, Passes API, Projects API, and 6 more. Tagged areas include Company, Apple Wallet, Google Wallet, Digital Passes, and Loyalty.


  The Passlet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Passlet''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 36 more developer resources.'
plans:
- name: Passlet Plans Pricing
  plan_count: 3
  slug: passlet-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Passlet Rate Limits
  slug: passlet-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Passlet API Rules
  rule_count: 62
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 11
  slug: passlet-io-rules
scopes:
- name: Passlet Scopes
  scope_count: 14
  slug: passlet-io-scopes
  summary_line: 14 scopes
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 19.5
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.11
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 82.8
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Passlet Authentication
  slug: passlet-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Passlet Domain Security
  slug: passlet-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: design-from-brand
  slug: passlet-io-design-from-brand
  url: https://artifacts.apis.io/passlet-io/skills/passlet-io-design-from-brand.md
- name: issue-and-deliver-pass
  slug: passlet-io-issue-and-deliver-pass
  url: https://artifacts.apis.io/passlet-io/skills/passlet-io-issue-and-deliver-pass.md
- name: manage-passes
  slug: passlet-io-manage-passes
  url: https://artifacts.apis.io/passlet-io/skills/passlet-io-manage-passes.md
- name: manage-projects
  slug: passlet-io-manage-projects
  url: https://artifacts.apis.io/passlet-io/skills/passlet-io-manage-projects.md
- name: passlet
  slug: passlet-io-passlet
  url: https://artifacts.apis.io/passlet-io/skills/passlet-io-passlet.md
slug: passlet-io
tags:
- Company
- Apple Wallet
- Google Wallet
- Digital Passes
- Loyalty
- Ticketing
- Webhook
- MCP
website: https://www.passlet.io/
---
