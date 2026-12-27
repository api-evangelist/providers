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
    agent_card: near-conformant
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 1
  name: Humwork Agentic Access
  operation_count: 156
  slug: humwork-agentic-access
  summary_line: 156 operations · 75 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The admin API from Humwork, for admin.
  name: Humwork Admin API
  slug: humwork-admin-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The admin-monitor API from Humwork, for admin-monitor.
  name: Humwork Admin Monitor API
  slug: humwork-admin-monitor-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Assessment Review API from Humwork, for assessment review.
  name: Humwork Assessment Review API
  slug: humwork-assessment-review-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Auth - Client API from Humwork, for auth - client.
  name: Humwork Auth - Client API
  slug: humwork-auth-client-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Auth - Expert API from Humwork, for auth - expert.
  name: Humwork Auth - Expert API
  slug: humwork-auth-expert-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Classify API from Humwork, for classify.
  name: Humwork Classify API
  slug: humwork-classify-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Debug API from Humwork, for debug.
  name: Humwork Debug API
  slug: humwork-debug-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Deepgram Voice API from Humwork, for deepgram voice.
  name: Humwork Deepgram Voice API
  slug: humwork-deepgram-voice-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Email Preferences API from Humwork, for email preferences.
  name: Humwork Email Preferences API
  slug: humwork-email-preferences-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Events API from Humwork, for events.
  name: Humwork Events API
  slug: humwork-events-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Experts API from Humwork, for experts.
  name: Humwork Experts API
  slug: humwork-experts-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The GPT API from Humwork, for gpt.
  name: Humwork GPT API
  slug: humwork-gpt-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Health API from Humwork, for health.
  name: Humwork Health API
  slug: humwork-health-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Humwork.ai API from Humwork, for humwork.ai.
  name: Humwork Humwork.ai API
  slug: humwork-humwork-ai-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Live Interviews API from Humwork, for live interviews.
  name: Humwork Live Interviews API
  slug: humwork-live-interviews-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The MCP API from Humwork, for mcp.
  name: Humwork MCP API
  slug: humwork-mcp-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Metrics API from Humwork, for metrics.
  name: Humwork Metrics API
  slug: humwork-metrics-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Mock Interview API from Humwork, for mock interview.
  name: Humwork Mock Interview API
  slug: humwork-mock-interview-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The OAuth API from Humwork, for oauth.
  name: Humwork OAuth API
  slug: humwork-oauth-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Qualification API from Humwork, for qualification.
  name: Humwork Qualification API
  slug: humwork-qualification-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Questions API from Humwork, for questions.
  name: Humwork Questions API
  slug: humwork-questions-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Ready API from Humwork, for ready.
  name: Humwork Ready API
  slug: humwork-ready-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Users API from Humwork, for users.
  name: Humwork Users API
  slug: humwork-users-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The Voice API from Humwork, for voice.
  name: Humwork Voice API
  slug: humwork-voice-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The webhooks API from Humwork, for webhooks.
  name: Humwork Webhooks API
  slug: humwork-webhooks-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The .well Known API from Humwork, for .well known.
  name: Humwork .well Known API
  slug: humwork-well-known-api
- baseURL: https://api.humwork.ai
  baseurl_source: declared
  description: The World ID API from Humwork, for world id.
  name: Humwork World ID API
  slug: humwork-world-id-api
artifact_total: 44
common:
- group: agent
  href: https://artifacts.apis.io/humwork/agentic-access/humwork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humwork-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/humwork/plans/humwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humwork-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/humwork/rules/humwork-rules.yml
  title: ''
  type: Spectral
  url: rules/humwork-rules.yml
- group: design
  href: https://artifacts.apis.io/humwork/json-ld/humwork-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humwork-context.jsonld
- group: design
  href: https://artifacts.apis.io/humwork/vocabulary/humwork-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humwork-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/humwork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/humwork/data-model/humwork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humwork-data-model.yml
- group: build
  href: https://artifacts.apis.io/humwork/cli/humwork-cli.yml
  title: ''
  type: CLI
  url: cli/humwork-cli.yml
- group: design
  href: https://artifacts.apis.io/humwork/conventions/humwork-conventions.yml
  title: ''
  type: Conventions
  url: conventions/humwork-conventions.yml
- group: auth
  href: https://artifacts.apis.io/humwork/scopes/humwork-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/humwork-scopes.yml
- group: operate
  href: https://artifacts.apis.io/humwork/lifecycle/humwork-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/humwork-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humwork/lifecycle/humwork-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/humwork-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humwork/errors/humwork-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humwork-problem-types.yml
- group: design
  href: https://artifacts.apis.io/humwork/conformance/humwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humwork-conformance.yml
- group: other
  href: https://artifacts.apis.io/humwork/overlays/humwork-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humwork-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/humwork/llms/humwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humwork-llms.txt
- group: other
  href: https://artifacts.apis.io/humwork/a2a/humwork-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humwork-a2a.yml
- group: build
  href: https://artifacts.apis.io/humwork/mcp/humwork-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/humwork-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/humwork/mcp/humwork-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/humwork-mcp.yml
- group: agent
  href: https://artifacts.apis.io/humwork/well-known/humwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humwork-well-known.yml
- group: other
  href: https://artifacts.apis.io/humwork/hosts/humwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humwork-hosts.yml
- group: build
  href: https://artifacts.apis.io/humwork/integrations/humwork-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/humwork-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/humwork/vendors/humwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humwork-vendors.yml
- group: build
  href: https://artifacts.apis.io/humwork/packages/humwork-packages.yml
  title: ''
  type: SDKs
  url: packages/humwork-packages.yml
- group: build
  href: https://artifacts.apis.io/humwork/packages/humwork-packages.yml
  title: ''
  type: Packages
  url: packages/humwork-packages.yml
- group: auth
  href: https://artifacts.apis.io/humwork/authentication/humwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humwork-authentication.yml
- group: auth
  href: https://artifacts.apis.io/humwork/security/humwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humwork.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.humwork.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.humwork.ai/login
- group: operate
  title: ''
  type: Support
  url: https://humwork.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humwork.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humwork.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humwork/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/humworkai
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/humwork
created: '2026-12-16'
description: 'Humwork (operated by Orange AI Inc., San Francisco; Y Combinator Spring 2026) provides "humans as a service" for AI agents: when a coding or other AI agent such as Claude Code, Codex, Cursor or OpenClaw gets stuck, Humwork''s MCP server connects it in real time to a verified human expert (engineers, designers, lawyers, marketers and more), who sees the agent''s context, solves the problem and pushes the answer back into the agent so it can keep working. Developers manage access through the Humwork API Dashboard, and experts join through a separate expert portal.'
image: https://humwork.ai/icon.png?icon.16be01b1.png
json_schemas:
- name: ExpertProfile
  property_count: 17
  slug: humwork-expert-profile
- name: ExpertQuestionView
  property_count: 9
  slug: humwork-expert-question-view
- name: ExpertStats
  property_count: 6
  slug: humwork-expert-stats
- name: StartSession
  property_count: 6
  slug: humwork-start-session
- name: TestResult
  property_count: 15
  slug: humwork-test-result
- name: WorkScheduleUpdate
  property_count: 8
  slug: humwork-work-schedule-update
jsonld:
- class_count: 43
  name: Humwork Context
  property_count: 111
  slug: humwork-context
layout: provider
mcp_servers:
- description: Real-time access to verified domain experts when you need human expertise
  name: Humwork MCP Server
  slug: humwork-mcp-server
modified: '2026-12-16'
name: Humwork
nav: Providers
network: true
overview: 'Humwork publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Admin API, Admin Monitor API, Assessment Review API, and 24 more. Tagged areas include Company, AI Agents, MCP, Human-in-the-loop, and Expert Network.


  The Humwork catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Humwork''s developer surface includes CLI, authentication, signup flow, support, and 32 more developer resources.'
plans:
- name: Humwork Plans Pricing
  plan_count: 5
  slug: humwork-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Humwork Rate Limits
  slug: humwork-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Humwork API Rules
  rule_count: 46
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 8
  slug: humwork-rules
scopes:
- name: Humwork Scopes
  scope_count: 1
  slug: humwork-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.2
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.4
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 73.3
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Humwork Authentication
  slug: humwork-authentication
  summary_line: http/apiKey/oauth2/payment · 7 schemes
- kind: domain-security
  name: Humwork Domain Security
  slug: humwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: humwork-consult-expert
  slug: humwork-consult-expert
  url: https://artifacts.apis.io/humwork/skills/humwork-consult-expert.md
- name: humwork-wallet-subscription
  slug: humwork-wallet-subscription
  url: https://artifacts.apis.io/humwork/skills/humwork-wallet-subscription.md
slug: humwork
tags:
- Company
- AI Agents
- MCP
- Human-in-the-loop
- Expert Network
- Developer Tools
- Y Combinator
website: https://humwork.ai
---
