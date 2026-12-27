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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Circles Agentic Access
  operation_count: 21
  slug: usecircles-app-agentic-access
  summary_line: 21 operations · 5 acting
api_count: 2
apis:
- baseURL: https://app.usecircles.app
  baseurl_source: declared
  description: The Connect API from Circles, for connect.
  name: Circles Connect API
  slug: usecircles-app-connect-api
- baseURL: https://app.usecircles.app
  baseurl_source: declared
  description: The Media API from Circles, for media.
  name: Circles Media API
  slug: usecircles-app-media-api
- baseURL: https://app.usecircles.app
  baseurl_source: declared
  description: The Reads API from Circles, for reads.
  name: Circles Reads API
  slug: usecircles-app-reads-api
- baseURL: https://app.usecircles.app
  baseurl_source: declared
  description: The Targets API from Circles, for targets.
  name: Circles Targets API
  slug: usecircles-app-targets-api
- baseURL: https://app.usecircles.app
  baseurl_source: declared
  description: The Writes API from Circles, for writes.
  name: Circles Writes API
  slug: usecircles-app-writes-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/usecircles-app/agentic-access/usecircles-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usecircles-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/usecircles-app/rate-limits/usecircles-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usecircles-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usecircles-app/plans/usecircles-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usecircles-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usecircles-app/rules/usecircles-app-rules.yml
  title: ''
  type: Spectral
  url: rules/usecircles-app-rules.yml
- group: design
  href: https://artifacts.apis.io/usecircles-app/vocabulary/usecircles-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usecircles-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usecircles-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/usecircles-app/changelog/usecircles-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usecircles-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/usecircles-app/conventions/usecircles-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usecircles-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/usecircles-app/conventions/usecircles-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usecircles-app-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://usecircles.app/security
- group: auth
  href: https://artifacts.apis.io/usecircles-app/authentication/usecircles-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usecircles-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usecircles-app/scopes/usecircles-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usecircles-app-scopes.yml
- group: operate
  href: https://artifacts.apis.io/usecircles-app/lifecycle/usecircles-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/usecircles-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usecircles-app/lifecycle/usecircles-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usecircles-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usecircles-app/errors/usecircles-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usecircles-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usecircles-app/conformance/usecircles-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usecircles-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/usecircles-app/overlays/usecircles-app-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usecircles-app-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/usecircles-app/llms/usecircles-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usecircles-app-llms.txt
- group: build
  href: https://artifacts.apis.io/usecircles-app/mcp/usecircles-app-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/usecircles-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usecircles-app/mcp/usecircles-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usecircles-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usecircles-app/well-known/usecircles-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usecircles-app-security.txt
- group: agent
  href: https://artifacts.apis.io/usecircles-app/well-known/usecircles-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usecircles-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/usecircles-app/hosts/usecircles-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usecircles-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/usecircles-app/integrations/usecircles-app-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/usecircles-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usecircles-app/vendors/usecircles-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usecircles-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://usecircles.app/en/security
- group: auth
  href: https://artifacts.apis.io/usecircles-app/security/usecircles-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/usecircles-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/usecircles-app/security/usecircles-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usecircles-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usecircles-app/security/usecircles-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usecircles-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usecircles.app/en
- group: docs
  title: ''
  type: Documentation
  url: https://usecircles.app/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.usecircles.app/api/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://usecircles.app/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://usecircles.app/start?lang=en
- group: operate
  title: ''
  type: Support
  url: https://usecircles.app/en/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.usecircles.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usecircles.app/en/privacy
created: '2026-12-24'
description: Circles connects a personal WhatsApp account to AI assistants such as Claude, ChatGPT, Claude Code, Grok and any client that speaks the Model Context Protocol. It runs in the cloud as a hosted remote MCP server reached over OAuth, letting a user ask their assistant what they missed in a chat, search messages and files, transcribe voice notes and reply without leaving the assistant. Each account connects to WhatsApp from a dedicated IP, access is scoped per chat (hidden, read-only or read-and-send), and every assistant action is written to an activity log. Circles is independent and not made by, affiliated with or endorsed by WhatsApp or Meta.
image: https://usecircles.app/brand/og-en.png?v=5f92752f2d29
layout: provider
mcp_servers:
- description: 'Circles publishes a hosted, remote Model Context Protocol server at

    https://app.usecircles.app/api/mcp. It is reached over Streamable HTTP

    (stateless JSON-RPC over HTTP POST) and authenticated with OA'
  name: Circles MCP server
  slug: circles-mcp-server
modified: '2026-12-24'
name: Circles
nav: Providers
network: true
overview: 'Circles publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Connect API, Media API, Reads API, and 2 more. Tagged areas include WhatsApp, Messaging, AI Assistant, MCP, and OAuth.


  The Circles catalog on APIs.io includes 1 Spectral governance ruleset.


  Circles'' developer surface includes changelog, authentication, documentation, API reference, pricing, signup flow, support, and 30 more developer resources.'
plans:
- name: Circles Plans Pricing
  plan_count: 3
  slug: usecircles-app-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 21
  name: Circles Rate Limits
  slug: usecircles-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Circles API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 6
  slug: usecircles-app-rules
scopes:
- name: Circles Scopes
  scope_count: 3
  slug: usecircles-app-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 17.9
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 61.5
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Circles Authentication
  slug: usecircles-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Circles Domain Security
  slug: usecircles-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Circles Vulnerability Disclosure
  slug: usecircles-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Circles Trust Center
  slug: usecircles-app-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 5
skills:
- name: catch-up-on-whatsapp
  slug: usecircles-app-catch-up
  url: https://artifacts.apis.io/usecircles-app/skills/usecircles-app-catch-up.md
- name: circles-whatsapp
  slug: usecircles-app-circles-whatsapp
  url: https://artifacts.apis.io/usecircles-app/skills/usecircles-app-circles-whatsapp.md
- name: fetch-whatsapp-attachment
  slug: usecircles-app-fetch-attachment
  url: https://artifacts.apis.io/usecircles-app/skills/usecircles-app-fetch-attachment.md
- name: search-whatsapp-messages
  slug: usecircles-app-search-messages
  url: https://artifacts.apis.io/usecircles-app/skills/usecircles-app-search-messages.md
- name: send-whatsapp-message
  slug: usecircles-app-send-message
  url: https://artifacts.apis.io/usecircles-app/skills/usecircles-app-send-message.md
slug: usecircles-app
tags:
- WhatsApp
- Messaging
- AI Assistant
- MCP
- OAuth
- Chat
- Voice Transcription
- Personal Messaging
- Remote MCP Server
website: https://usecircles.app/en
---
