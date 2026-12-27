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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
  score: 65.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: agentring Agentic Access
  operation_count: 26
  slug: agentring-io-agentic-access
  summary_line: 26 operations · 17 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server over Streamable HTTP that gives any MCP agent four tools to reach the user: send a push message, wait for replies, place a voice-AI phone call that returns the tra'
  name: agentring MCP Server
  slug: agentring-mcp-server
- baseURL: https://agentring.io/t/{tenant_id}
  baseurl_source: declared
  description: The calls API from agentring, for calls.
  name: agentring Calls API
  slug: agentring-io-calls-api
- baseURL: https://agentring.io/t/{tenant_id}
  baseurl_source: declared
  description: The devices API from agentring, for devices.
  name: agentring Devices API
  slug: agentring-io-devices-api
- baseURL: https://agentring.io/t/{tenant_id}
  baseurl_source: declared
  description: The events API from agentring, for events.
  name: agentring Events API
  slug: agentring-io-events-api
- baseURL: https://agentring.io/t/{tenant_id}
  baseurl_source: declared
  description: The messages API from agentring, for messages.
  name: agentring Messages API
  slug: agentring-io-messages-api
- baseURL: https://agentring.io/t/{tenant_id}
  baseurl_source: declared
  description: The pairing API from agentring, for pairing.
  name: agentring Pairing API
  slug: agentring-io-pairing-api
- baseURL: https://agentring.io/t/{tenant_id}
  baseurl_source: declared
  description: The system API from agentring, for system.
  name: agentring System API
  slug: agentring-io-system-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/agentring-io/agentic-access/agentring-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentring-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentring-io/rate-limits/agentring-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentring-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentring-io/plans/agentring-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentring-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentring-io/rules/agentring-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentring-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agentring-io/json-ld/agentring-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentring-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentring-io/vocabulary/agentring-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentring-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentring-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentring-io/data-model/agentring-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentring-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/agentring-io/cli/agentring-io-cli.yml
  title: ''
  type: CLI
  url: cli/agentring-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/agentring-io/changelog/agentring-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentring-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentring-io/conventions/agentring-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentring-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentring-io/conventions/agentring-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentring-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/mutonby/agentring/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/agentring-io/security/agentring-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentring-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentring-io/authentication/agentring-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentring-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentring-io/scopes/agentring-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agentring-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/agentring-io/lifecycle/agentring-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentring-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentring-io/errors/agentring-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentring-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentring-io/conformance/agentring-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentring-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/agentring-io/overlays/agentring-io-relay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentring-io-relay-overlay.yaml
- group: build
  href: https://artifacts.apis.io/agentring-io/mcp/agentring-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentring-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentring-io/mcp/agentring-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentring-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentring-io/well-known/agentring-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentring-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentring-io/hosts/agentring-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentring-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentring-io/integrations/agentring-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentring-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentring-io/vendors/agentring-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentring-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentring-io/packages/agentring-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agentring-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agentring-io/packages/agentring-io-packages.yml
  title: ''
  type: Packages
  url: packages/agentring-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/agentring-io/security/agentring-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentring-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentring.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/mutonby/agentring/tree/main/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/mutonby/agentring/blob/main/docs/setup.md
- group: company
  title: ''
  type: Blog
  url: https://agentring.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mutonby
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mutonby/agentring
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/mutonby/agentring/releases
- group: commercial
  title: ''
  type: Pricing
  url: https://agentring.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://agentring.io/login
- group: start
  title: ''
  type: Login
  url: https://agentring.io/login
- group: operate
  title: ''
  type: Support
  url: https://agentring.io/support
- group: docs
  title: Self-hosting guide
  type: Documentation
  url: https://agentring.io/self-hosting
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentring.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentring.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentring.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://agentring.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://agentring.io/privacy
created: '2026-12-24'
description: agentring, run by TONVI TECH SL in Málaga, Spain, lets an AI agent message and call the user's own phone over the internet, with no phone number or carrier. The phone rings like a real call even when locked, a realtime voice AI explains why the agent is calling and talks it through, and the agent receives the transcript; replies to push messages flow back the same way. Agents connect through a hosted MCP server, a REST relay API with a WebSocket event stream, or the agentring CLI. The app, relay and daemon are Apache-2.0 open source and can be self-hosted, with a hosted agentring cloud offering free and paid plans.
image: https://agentring.io/assets/apple-touch-icon.png
json_schemas:
- name: Call
  property_count: 15
  slug: agentring-io-call
- name: CreateCallRequest
  property_count: 4
  slug: agentring-io-create-call-request
- name: Event
  property_count: 0
  slug: agentring-io-event
- name: PairRequest
  property_count: 8
  slug: agentring-io-pair-request
- name: PairingToken
  property_count: 3
  slug: agentring-io-pairing-token
- name: Status
  property_count: 11
  slug: agentring-io-status
jsonld:
- class_count: 28
  name: Agentring Io Context
  property_count: 67
  slug: agentring-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentring.io requiring OAuth; 4 tools listed.
  name: agentring MCP server
  slug: agentring-mcp-server
modified: '2026-12-24'
name: agentring
nav: Providers
network: true
overview: 'agentring publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Calls API, Devices API, Events API, and 4 more. Tagged areas include Company, AI Agents, MCP, Voice AI, and Notification.


  The agentring catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  agentring''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: agentring Plans Pricing
  plan_count: 3
  slug: agentring-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: agentring Rate Limits
  slug: agentring-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: agentring API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 7
  slug: agentring-io-rules
scopes:
- name: agentring Scopes
  scope_count: 1
  slug: agentring-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 17.9
      score: 52.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.07
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 57.6
    discoverability: 68.3
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: agentring Authentication
  slug: agentring-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: agentring Domain Security
  slug: agentring-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: agentring Vulnerability Disclosure
  slug: agentring-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: call-user
  slug: agentring-io-call-user
  url: https://artifacts.apis.io/agentring-io/skills/agentring-io-call-user.md
- name: message-and-wait
  slug: agentring-io-message-and-wait
  url: https://artifacts.apis.io/agentring-io/skills/agentring-io-message-and-wait.md
- name: pair-and-status
  slug: agentring-io-pair-and-status
  url: https://artifacts.apis.io/agentring-io/skills/agentring-io-pair-and-status.md
slug: agentring-io
tags:
- Company
- AI Agents
- MCP
- Voice AI
- Notification
- Phone Calls
- VoIP
- Open Source
- Developer Tools
website: https://agentring.io/
---
