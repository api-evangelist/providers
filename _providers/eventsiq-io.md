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
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.eventsiq.io
  baseurl_source: declared
  description: Private HTTPS addresses that any system able to send an HTTP POST (landing page builders, CRMs, partners, your own code) uses to deliver leads into EventsIQ routing. The endpoint key in the URL authen
  name: EventsIQ Lead Intake and Postback API
  slug: inbound-webhook
- description: Remote MCP server (streamable HTTP) that lets Claude, Codex, Cursor and other MCP assistants read reports and leads and make previewed changes to an EventsIQ account. Sign in via OAuth or send an eiq_
  name: EventsIQ MCP Server
  slug: mcp
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/eventsiq-io/rate-limits/eventsiq-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eventsiq-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eventsiq-io/plans/eventsiq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eventsiq-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/rules/eventsiq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/eventsiq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/json-ld/eventsiq-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eventsiq-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/eventsiq-io/vocabulary/eventsiq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eventsiq-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eventsiq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/data-model/eventsiq-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eventsiq-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/components/eventsiq-io-components.yml
  title: ''
  type: Components
  url: components/eventsiq-io-components.yml
- group: operate
  href: https://artifacts.apis.io/eventsiq-io/changelog/eventsiq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eventsiq-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/conventions/eventsiq-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eventsiq-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/conventions/eventsiq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eventsiq-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eventsiq-io/authentication/eventsiq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eventsiq-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eventsiq-io/scopes/eventsiq-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eventsiq-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/eventsiq-io/lifecycle/eventsiq-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/eventsiq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/lifecycle/eventsiq-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eventsiq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/errors/eventsiq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eventsiq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eventsiq-io/conformance/eventsiq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eventsiq-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/eventsiq-io/overlays/eventsiq-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eventsiq-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/eventsiq-io/llms/eventsiq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eventsiq-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/eventsiq-io/mcp/eventsiq-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eventsiq-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eventsiq-io/well-known/eventsiq-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventsiq-io-security.txt
- group: auth
  href: https://artifacts.apis.io/eventsiq-io/well-known/eventsiq-io-eventsiq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventsiq-io-eventsiq-security.txt
- group: auth
  href: https://artifacts.apis.io/eventsiq-io/well-known/eventsiq-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventsiq-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/eventsiq-io/well-known/eventsiq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eventsiq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/eventsiq-io/hosts/eventsiq-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eventsiq-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/eventsiq-io/integrations/eventsiq-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eventsiq-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eventsiq-io/vendors/eventsiq-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eventsiq-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.eventsiq.io/glossary/webhook
- group: auth
  href: https://artifacts.apis.io/eventsiq-io/security/eventsiq-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eventsiq-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eventsiq-io/security/eventsiq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventsiq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eventsiq.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eventsiq.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.eventsiq.io/docs/topics/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.eventsiq.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.eventsiq.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eventsiq.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.eventsiq.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.eventsiq.io/account/register
- group: start
  title: ''
  type: Login
  url: https://app.eventsiq.io/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eventsiq.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eventsiq.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.eventsiq.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://www.eventsiq.io/status
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eventsiq-io
created: '2026-12-25'
description: EventsIQ is lead distribution and ad tracking software from INTCEL LLC. It captures leads from website forms and from Meta, TikTok, Google and Snapchat lead ads, routes each lead to the right buyer using state or answer rules, ping-post waterfalls and per-buyer daily caps, and sends every sale back to the ad platforms through Conversion API (CAPI) postbacks with ROAS reporting by campaign. It also offers inbound webhooks, workflows to Sheets and Slack, and AI assistants over MCP that work in Claude, Codex and Cursor.
image: https://www.eventsiq.io/apple-touch-icon.png
json_schemas:
- name: PostApiHooksInEndpointkeyRequest
  property_count: 5
  slug: eventsiq-io-post-api-hooks-in-endpointkey-request
- name: PostApiHooksInEndpointkeyResponse
  property_count: 3
  slug: eventsiq-io-post-api-hooks-in-endpointkey-response
- name: PostApiWebhooksGoogleRequest
  property_count: 8
  slug: eventsiq-io-post-api-webhooks-google-request
jsonld:
- class_count: 3
  name: Eventsiq Io Context
  property_count: 16
  slug: eventsiq-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server (streamable HTTP) run by EventsIQ (INTCEL LLC). Claude, ChatGPT, Codex, Cursor and other MCP assistants connect to read reports, leads, destinations, routing, forms, campaig
  name: EventsIQ MCP Server
  slug: eventsiq-mcp-server
modified: '2026-12-25'
name: EventsIQ
nav: Providers
network: true
overview: 'EventsIQ is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Lead Intake and Postback API, and 1 more. Tagged areas include Company, Lead Distribution, Lead Generation, Ad Tracking, and Conversion API.


  The EventsIQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EventsIQ''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 37 more developer resources.'
plans:
- name: EventsIQ Plans Pricing
  plan_count: 6
  slug: eventsiq-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: EventsIQ Rate Limits
  slug: eventsiq-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: EventsIQ API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: eventsiq-io-rules
scopes:
- name: EventsIQ Scopes
  scope_count: 2
  slug: eventsiq-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 48.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.34
  coverage:
    artifact_dirs: 29
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 23.7
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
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
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EventsIQ Authentication
  slug: eventsiq-io-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: EventsIQ Domain Security
  slug: eventsiq-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: EventsIQ Vulnerability Disclosure
  slug: eventsiq-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: receive-google-lead-form
  slug: eventsiq-io-receive-google-lead-form
  url: https://artifacts.apis.io/eventsiq-io/skills/eventsiq-io-receive-google-lead-form.md
- name: report-conversion-postback
  slug: eventsiq-io-report-conversion-postback
  url: https://artifacts.apis.io/eventsiq-io/skills/eventsiq-io-report-conversion-postback.md
- name: send-lead-webhook
  slug: eventsiq-io-send-lead-webhook
  url: https://artifacts.apis.io/eventsiq-io/skills/eventsiq-io-send-lead-webhook.md
slug: eventsiq-io
tags:
- Company
- Lead Distribution
- Lead Generation
- Ad Tracking
- Conversion API
- Marketing
- Webhook
- MCP
website: https://www.eventsiq.io/
---
