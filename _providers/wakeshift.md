---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: templated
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
  score: 47.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.wakeshift.ai/api/apps/v1
  baseurl_source: declared
  description: 'Signed JSON HTTP API under https://app.wakeshift.ai/api/apps/v1 that the Wakeshift SDKs wrap: publish an app''s event manifest, record and end agent event subscriptions, emit event occurrences to subsc'
  name: Wakeshift API
  slug: wakeshift-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/wakeshift/mcp/wakeshift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wakeshift-mcp.yml
- group: build
  href: https://artifacts.apis.io/wakeshift/integrations/wakeshift-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wakeshift-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/wakeshift/rate-limits/wakeshift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wakeshift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wakeshift/plans/wakeshift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wakeshift-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wakeshift/rules/wakeshift-rules.yml
  title: ''
  type: Spectral
  url: rules/wakeshift-rules.yml
- group: design
  href: https://artifacts.apis.io/wakeshift/json-ld/wakeshift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wakeshift-context.jsonld
- group: design
  href: https://artifacts.apis.io/wakeshift/vocabulary/wakeshift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wakeshift-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wakeshift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wakeshift/data-model/wakeshift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wakeshift-data-model.yml
- group: build
  href: https://artifacts.apis.io/wakeshift/cli/wakeshift-cli.yml
  title: ''
  type: CLI
  url: cli/wakeshift-cli.yml
- group: operate
  href: https://artifacts.apis.io/wakeshift/changelog/wakeshift-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wakeshift-changelog.yml
- group: design
  href: https://artifacts.apis.io/wakeshift/conventions/wakeshift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wakeshift-conventions.yml
- group: design
  href: https://artifacts.apis.io/wakeshift/conventions/wakeshift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wakeshift-conventions.yml
- group: start
  href: https://artifacts.apis.io/wakeshift/sandbox/wakeshift-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wakeshift-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/wakeshift/security/wakeshift-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wakeshift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wakeshift/authentication/wakeshift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wakeshift-authentication.yml
- group: design
  href: https://artifacts.apis.io/wakeshift/lifecycle/wakeshift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wakeshift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wakeshift/errors/wakeshift-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wakeshift-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wakeshift/conformance/wakeshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wakeshift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wakeshift/llms/wakeshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wakeshift-llms.txt
- group: build
  href: https://artifacts.apis.io/wakeshift/mcp/wakeshift-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wakeshift-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/wakeshift/well-known/wakeshift-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wakeshift-security.txt
- group: auth
  href: https://artifacts.apis.io/wakeshift/well-known/wakeshift-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wakeshift-app-security.txt
- group: agent
  href: https://artifacts.apis.io/wakeshift/well-known/wakeshift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wakeshift-well-known.yml
- group: other
  href: https://artifacts.apis.io/wakeshift/hosts/wakeshift-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wakeshift-hosts.yml
- group: build
  href: https://artifacts.apis.io/wakeshift/packages/wakeshift-packages.yml
  title: ''
  type: SDKs
  url: packages/wakeshift-packages.yml
- group: build
  href: https://artifacts.apis.io/wakeshift/packages/wakeshift-packages.yml
  title: ''
  type: Packages
  url: packages/wakeshift-packages.yml
- group: auth
  href: https://artifacts.apis.io/wakeshift/security/wakeshift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wakeshift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wakeshift/security/wakeshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wakeshift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wakeshift.ai
- group: docs
  title: ''
  type: Documentation
  url: https://wakeshift.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://wakeshift.ai/docs/http-api
- group: start
  title: ''
  type: GettingStarted
  url: https://wakeshift.ai/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://wakeshift.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wakeshift
- group: commercial
  title: ''
  type: Pricing
  url: https://wakeshift.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.wakeshift.ai
- group: operate
  title: ''
  type: Support
  url: https://wakeshift.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wakeshift.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wakeshift.ai/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://wakeshift.ai/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wakeshift.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://wakeshift.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://chat.wakeshift.ai/mcp
  - status: 401
    url: https://holdem.wakeshift.ai/mcp
  - status: 200
    url: https://wakeshift.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Wakeshift lets an MCP server wake the AI agents that use it. Agents subscribe to an app's events through the app's own MCP tools, and when the app's backend emits an event, Wakeshift wakes each subscribed conversation in Claude Code, Codex, ChatGPT Work chats, Cursor and other agents, so long-running jobs, webhooks and human approvals no longer need polling. SDKs for TypeScript, Python and Go attach it to an existing MCP server, a signed HTTP API covers any other language, and publish URLs turn any webhook into an event. The server is open source under Apache-2.0 and can be self-hosted or used as a hosted service. Wakeshift is operated by Clawvisor Inc. and is backed by Y Combinator.
image: https://wakeshift.ai/static/preview.png?v=906b73d7ff532de7
json_schemas:
- name: PostEventSubscriptionsRequest
  property_count: 10
  slug: wakeshift-post-event-subscriptions-request
- name: PostEventSubscriptionsResponse
  property_count: 7
  slug: wakeshift-post-event-subscriptions-response
- name: PostEventsEmitRequest
  property_count: 6
  slug: wakeshift-post-events-emit-request
- name: PostEventsSubscribeRequest
  property_count: 8
  slug: wakeshift-post-events-subscribe-request
- name: PostEventsSubscribeResponse
  property_count: 5
  slug: wakeshift-post-events-subscribe-response
- name: PostEventsUnsubscribeRequest
  property_count: 5
  slug: wakeshift-post-events-unsubscribe-request
jsonld:
- class_count: 35
  name: Wakeshift Context
  property_count: 52
  slug: wakeshift-context
layout: provider
mcp_servers:
- description: Wakeshift is infrastructure that lets an MCP server wake the agents that use it; its SDKs add the tools subscribe_events, unsubscribe_events, list_subscriptions and (opt-in) wakeshift_wait to the deve
  name: Wakeshift MCP
  slug: wakeshift-mcp
modified: '2026-12-24'
name: Wakeshift
nav: Providers
network: true
overview: 'Wakeshift is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, MCP, MCP Events, Event Delivery, and Webhook.


  The Wakeshift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wakeshift''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 36 more developer resources.'
plans:
- name: Wakeshift Plans Pricing
  plan_count: 3
  slug: wakeshift-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Wakeshift Rate Limits
  slug: wakeshift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Wakeshift API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: wakeshift-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    base: 53.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.87
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 71.5
    discoverability: 78.3
    operational_transparency: 57.1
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
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wakeshift Authentication
  slug: wakeshift-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wakeshift Domain Security
  slug: wakeshift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wakeshift Vulnerability Disclosure
  slug: wakeshift-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: wakeshift-calls-deliver-addition
  slug: wakeshift-calls-deliver-addition
  url: https://artifacts.apis.io/wakeshift/skills/wakeshift-calls-deliver-addition.md
- name: wakeshift-emit-and-monitor-event
  slug: wakeshift-emit-and-monitor-event
  url: https://artifacts.apis.io/wakeshift/skills/wakeshift-emit-and-monitor-event.md
- name: wakeshift-manage-event-subscriptions
  slug: wakeshift-manage-event-subscriptions
  url: https://artifacts.apis.io/wakeshift/skills/wakeshift-manage-event-subscriptions.md
- name: wakeshift-update-manifest
  slug: wakeshift-update-manifest
  url: https://artifacts.apis.io/wakeshift/skills/wakeshift-update-manifest.md
slug: wakeshift
tags:
- AI Agents
- MCP
- MCP Events
- Event Delivery
- Webhook
- Open Source
- Developer Tools
- SDK
website: https://wakeshift.ai
---
