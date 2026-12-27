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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 4
  name: Glimpze Agentic Access
  operation_count: 182
  slug: glimpze-io-agentic-access
  summary_line: 182 operations · 98 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted remote Model Context Protocol server (streamable HTTP) that lets AI assistants such as Claude, ChatGPT and Cursor work with Glimpze support data: conversations, call transcripts, availability, '
  name: Glimpze MCP Server
  slug: glimpze-mcp-server
- description: Browser JavaScript API (window.GlimpzeWidget) loaded by the Glimpze widget script, used to open and configure the widget, prefill and identify visitors, read live availability and react to widget even
  name: Glimpze JavaScript SDK
  slug: glimpze-javascript-sdk
- baseURL: https://api.glimpze.io/functions/v1/api-v1
  baseurl_source: declared
  description: The Public API from Glimpze, for public.
  name: Glimpze Public API
  slug: glimpze-io-public-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/glimpze-io/agentic-access/glimpze-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glimpze-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/glimpze-io/rate-limits/glimpze-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/glimpze-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/glimpze-io/plans/glimpze-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glimpze-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/glimpze-io/rules/glimpze-io-rules.yml
  title: ''
  type: Spectral
  url: rules/glimpze-io-rules.yml
- group: design
  href: https://artifacts.apis.io/glimpze-io/json-ld/glimpze-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/glimpze-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/glimpze-io/vocabulary/glimpze-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glimpze-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/glimpze-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/glimpze-io/data-model/glimpze-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glimpze-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/glimpze-io/conventions/glimpze-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/glimpze-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/glimpze-io/conventions/glimpze-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glimpze-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/glimpze-io/scopes/glimpze-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/glimpze-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/glimpze-io/lifecycle/glimpze-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/glimpze-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/glimpze-io/errors/glimpze-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glimpze-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glimpze-io/conformance/glimpze-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glimpze-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/glimpze-io/overlays/glimpze-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/glimpze-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/glimpze-io/llms/glimpze-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glimpze-io-llms.txt
- group: build
  href: https://artifacts.apis.io/glimpze-io/mcp/glimpze-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/glimpze-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/glimpze-io/mcp/glimpze-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glimpze-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/glimpze-io/hosts/glimpze-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/glimpze-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/glimpze-io/integrations/glimpze-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/glimpze-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/glimpze-io/vendors/glimpze-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/glimpze-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/glimpze-io/packages/glimpze-io-packages.yml
  title: ''
  type: SDKs
  url: packages/glimpze-io-packages.yml
- group: build
  href: https://artifacts.apis.io/glimpze-io/packages/glimpze-io-packages.yml
  title: ''
  type: Packages
  url: packages/glimpze-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/glimpze-io/authentication/glimpze-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glimpze-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/glimpze-io/security/glimpze-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glimpze-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.glimpze.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.glimpze.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.glimpze.io/docs/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.glimpze.io/docs/guides
- group: company
  title: ''
  type: Blog
  url: https://www.glimpze.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glimpze.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.glimpze.io/support
- group: operate
  title: ''
  type: FAQ
  url: https://www.glimpze.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glimpze.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glimpze.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.glimpze.io/auth
- group: build
  title: ''
  type: Integrations
  url: https://www.glimpze.io/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/glimpze-io/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.glimpze.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.glimpze.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.glimpze.io/privacy
created: '2026-12-25'
description: Glimpze (Glimpze ApS, Frederiksberg, Denmark) is a live website engagement platform that combines live video and voice calls, live chat and a grounded AI assistant in one embeddable widget, with a real-time visitor feed for proactive outreach. Developers drive the widget through the window.GlimpzeWidget JavaScript SDK, read and act on conversations, visitors, calls, knowledge, widgets and analytics through a project-key REST API described by a published OpenAPI document, and connect AI assistants through a hosted remote MCP server that uses the same keys or OAuth sign-in.
image: https://www.glimpze.io/og-image.png
json_schemas:
- name: AnalyticsRollup
  property_count: 27
  slug: glimpze-io-analytics-rollup
- name: CallRecording
  property_count: 9
  slug: glimpze-io-call-recording
- name: CallSummary
  property_count: 15
  slug: glimpze-io-call-summary
- name: Message
  property_count: 14
  slug: glimpze-io-message
- name: Schedule
  property_count: 12
  slug: glimpze-io-schedule
- name: SetSchedule
  property_count: 0
  slug: glimpze-io-set-schedule
jsonld:
- class_count: 24
  name: Glimpze Io Context
  property_count: 130
  slug: glimpze-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.glimpze.io over streamable HTTP requiring OAuth; 38 tools listed.
  name: Glimpze MCP Server
  slug: io-github-danielsemecky-glimpze
modified: '2026-12-25'
name: Glimpze
nav: Providers
network: true
overview: 'Glimpze publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Public API, and 2 more. Tagged areas include Company, Live Chat, Video Chat, Customer Service, and Conversational AI.


  The Glimpze catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Glimpze''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 34 more developer resources.'
plans:
- name: Glimpze Plans Pricing
  plan_count: 3
  slug: glimpze-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Glimpze Rate Limits
  slug: glimpze-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Glimpze API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 8
  slug: glimpze-io-rules
scopes:
- name: Glimpze Scopes
  scope_count: 37
  slug: glimpze-io-scopes
  summary_line: 37 scopes
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 17.9
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Glimpze Authentication
  slug: glimpze-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Glimpze Domain Security
  slug: glimpze-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: check-availability-before-call
  slug: glimpze-io-check-availability-before-call
  url: https://artifacts.apis.io/glimpze-io/skills/glimpze-io-check-availability-before-call.md
- name: review-visitor-and-calls
  slug: glimpze-io-review-visitor-and-calls
  url: https://artifacts.apis.io/glimpze-io/skills/glimpze-io-review-visitor-and-calls.md
- name: triage-waiting-conversations
  slug: glimpze-io-triage-waiting-conversations
  url: https://artifacts.apis.io/glimpze-io/skills/glimpze-io-triage-waiting-conversations.md
slug: glimpze-io
tags:
- Company
- Live Chat
- Video Chat
- Customer Service
- Conversational AI
- Sales Engagement
- Website Widgets
- MCP
website: https://www.glimpze.io/
---
