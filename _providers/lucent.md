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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lucent Agentic Access
  operation_count: 6
  slug: lucent-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.lucenthq.com
  baseurl_source: declared
  description: The Insights API from Lucent — 1 operation(s) for insights.
  name: Lucent Insights API
  phrasing_intents:
  - id: listInsights
    intent: List recent AI insights
    question: What AI-generated insights has Lucent generated for my organization?
  phrasing_ops: 1
  slug: lucent-insights-api
- baseURL: https://app.lucenthq.com
  baseurl_source: declared
  description: The Issues API from Lucent — 2 operation(s) for issues.
  name: Lucent Issues API
  phrasing_intents:
  - id: listIssues
    intent: List issues in my organization
    question: What issues have been reported in my organization?
  - id: getIssue
    intent: Get one issue
    question: How do I look up a single issue by its ID?
  - id: updateIssueStatus
    intent: Change an issue's status
    question: How do I mark an issue as resolved?
  phrasing_ops: 3
  slug: lucent-issues-api
- baseURL: https://app.lucenthq.com
  baseurl_source: declared
  description: The Sdk API from Lucent — 1 operation(s) for sdk.
  name: Lucent Sdk API
  phrasing_intents:
  - id: sdkReplay
    intent: Submit a replay batch for a session
    question: How do I send rrweb events for a session window?
  phrasing_ops: 1
  slug: lucent-sdk-api
- baseURL: https://app.lucenthq.com
  baseurl_source: declared
  description: The Signals API from Lucent — 1 operation(s) for signals.
  name: Lucent Signals API
  phrasing_intents:
  - id: listSignals
    intent: List signals and their match counts
    question: Which signals are configured in my organization and how many matches do they have?
  phrasing_ops: 1
  slug: lucent-signals-api
arazzos:
- description: List unresolved issues, fetch the top one, and mark it resolved.
  name: Lucent — triage and resolve an issue
  slug: lucent-triage-and-resolve
artifact_total: 22
asyncapis:
- description: Lucent pushes signed HTTP callbacks to a receiver URL you register (Organization → Webhooks) when events happen in your organization. Deliveries are signed with HMAC-SHA256 (Lucent-Signature) and carr
  name: Lucent Webhooks
  slug: lucent-webhooks-asyncapi
collections:
- collection_type: open
  name: Lucent Insights API
  slug: open-lucent-insights-api
- collection_type: open
  name: Lucent Insights Issues API
  slug: open-lucent-issues-api
- collection_type: open
  name: Lucent Insights Sdk API
  slug: open-lucent-sdk-api
- collection_type: open
  name: Lucent Insights Signals API
  slug: open-lucent-signals-api
common:
- group: commercial
  href: https://artifacts.apis.io/lucent/plans/lucent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucent-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lucent/capabilities/lucent-capability-edges.yml
  title: Lucent Business Capability Map
  type: CapabilityMap
  url: capabilities/lucent-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lucent/agentic-access/lucent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lucent-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lucent/security/lucent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucent-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lucent/authentication/lucent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lucent/scopes/lucent-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lucent-scopes.yml
- group: agent
  href: https://artifacts.apis.io/lucent/mcp/lucent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lucent-mcp.yml
- group: build
  href: https://artifacts.apis.io/lucent/packages/lucent-packages.yml
  title: ''
  type: Packages
  url: packages/lucent-packages.yml
- group: build
  href: https://artifacts.apis.io/lucent/packages/lucent-packages.yml
  title: ''
  type: SDKs
  url: packages/lucent-packages.yml
- group: build
  href: https://artifacts.apis.io/lucent/cli/lucent-cli.yml
  title: ''
  type: CLI
  url: cli/lucent-cli.yml
- group: agent
  href: https://artifacts.apis.io/lucent/well-known/lucent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lucent-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lucent/llms/lucent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucent-llms.txt
- group: design
  href: https://artifacts.apis.io/lucent/conventions/lucent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lucent-conventions.yml
- group: design
  href: https://artifacts.apis.io/lucent/conventions/lucent-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lucent-conventions.yml
- group: design
  href: https://artifacts.apis.io/lucent/errors/lucent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lucent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lucent/lifecycle/lucent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lucent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lucent/conformance/lucent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucent-conformance.yml
- group: design
  href: https://artifacts.apis.io/lucent/data-model/lucent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lucent-data-model.yml
- group: docs
  href: https://artifacts.apis.io/lucent/asyncapi/lucent-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/lucent-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/lucent/asyncapi/lucent-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/lucent-webhooks-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/lucent/overlays/lucent-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lucent-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/lucent/arazzo/lucent-triage-and-resolve.yml
  title: Triage and resolve an issue
  type: Arazzo
  url: arazzo/lucent-triage-and-resolve.yml
- group: agent
  href: https://artifacts.apis.io/lucent/skills/lucent-triage-issues.md
  title: Triage Lucent issues
  type: AgentSkill
  url: skills/lucent-triage-issues.md
- group: agent
  href: https://artifacts.apis.io/lucent/skills/lucent-monitor-signals-insights.md
  title: Monitor Lucent signals and insights
  type: AgentSkill
  url: skills/lucent-monitor-signals-insights.md
- group: agent
  href: https://artifacts.apis.io/lucent/skills/lucent-ingest-replay.md
  title: Ingest a Lucent session replay
  type: AgentSkill
  url: skills/lucent-ingest-replay.md
- group: company
  title: ''
  type: Website
  url: https://lucenthq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lucenthq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lucenthq.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lucenthq.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lucenthq.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://lucenthq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lucenthq.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.lucenthq.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.lucenthq.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lucenthq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lucenthq.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://lucenthq.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lucent-ai
- group: commercial
  href: https://artifacts.apis.io/lucent/terms/lucent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lucent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lucent/privacy/lucent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lucent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lucent/eligibility/lucent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lucent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lucent/ai-preferences/lucent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lucent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lucent/data-license/lucent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lucent-data-license.yml
created: '2026-07-17'
description: 'Lucent is an AI product manager for session replay: it watches user session recordings continuously and automatically detects bugs and UX issues, surfacing them as prioritized, AI-verified issues with reproduction steps, console logs, network activity, and affected-user counts. It ingests rrweb session batches from a lightweight browser SDK (plus React Native and Flutter), imports replays from providers such as PostHog and Sentry, and exposes a REST Data API to read issues, signals, and insights and to update issue status, webhooks for issue events, and a hosted Model Context Protocol (MCP) server so agents like Claude and Cursor can query Lucent data directly. Founded 2025, Y Combinator Winter 2026 batch.'
finops:
- has_sources: true
  method: derived
  name: Lucent Finops
  primary_unit: subscription
  service_category: ''
  slug: lucent-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lucent.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.lucenthq.com over HTTP; 5 tools listed.
  name: Lucent MCP Server
  slug: lucent
modified: '2026-07-20'
name: Lucent
nav: Providers
network: true
overview: 'Lucent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Insights API, Issues API, Sdk API, and 1 more. Tagged areas include Company, Session Replay, Product Analytics, Bug Detection, and Observability.


  The Lucent catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lucent''s developer surface includes authentication, CLI, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Lucent Plans Pricing
  plan_count: 3
  slug: lucent-plans-pricing
- name: Lucent Price Estimates
  plan_count: 0
  slug: lucent-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Lucent API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 1
  slug: lucent-rules
scopes:
- name: Lucent Scopes
  scope_count: 2
  slug: lucent-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.45
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 59.6
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lucent/lucent-2026-07-25T225640.png
security:
- kind: authentication
  name: Lucent Authentication
  slug: lucent-authentication
  summary_line: apiKey/http/oauth2 · 2 schemes
- kind: domain-security
  name: Lucent Domain Security
  slug: lucent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Ingest a Lucent session replay
  slug: lucent-ingest-replay
  url: https://artifacts.apis.io/lucent/skills/lucent-ingest-replay.md
- name: Monitor Lucent signals and insights
  slug: lucent-monitor-signals-insights
  url: https://artifacts.apis.io/lucent/skills/lucent-monitor-signals-insights.md
- name: Triage Lucent issues
  slug: lucent-triage-issues
  url: https://artifacts.apis.io/lucent/skills/lucent-triage-issues.md
slug: lucent
tags:
- Company
- Session Replay
- Product Analytics
- Bug Detection
- Observability
- Artificial Intelligence
- Developer Tools
- MCP
- Webhook
website: https://lucenthq.com
---
