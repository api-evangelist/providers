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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://backend.assistant-api.com
  baseurl_source: declared
  description: The Assistant Cloud project API for threads, messages, runs, scores, engagement events, attachments, auth tokens, OTLP traces, project reads and user erasure, called from a server at backend.assistant
  name: Assistant Cloud API
  slug: assistant-ui-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/assistant-ui/rate-limits/assistant-ui-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/assistant-ui-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/assistant-ui/plans/assistant-ui-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assistant-ui-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/assistant-ui/rules/assistant-ui-rules.yml
  title: ''
  type: Spectral
  url: rules/assistant-ui-rules.yml
- group: design
  href: https://artifacts.apis.io/assistant-ui/json-ld/assistant-ui-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/assistant-ui-context.jsonld
- group: design
  href: https://artifacts.apis.io/assistant-ui/vocabulary/assistant-ui-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/assistant-ui-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/assistant-ui/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/assistant-ui/data-model/assistant-ui-data-model.yml
  title: ''
  type: DataModel
  url: data-model/assistant-ui-data-model.yml
- group: design
  href: https://artifacts.apis.io/assistant-ui/components/assistant-ui-components.yml
  title: ''
  type: Components
  url: components/assistant-ui-components.yml
- group: build
  href: https://artifacts.apis.io/assistant-ui/cli/assistant-ui-cli.yml
  title: ''
  type: CLI
  url: cli/assistant-ui-cli.yml
- group: operate
  href: https://artifacts.apis.io/assistant-ui/changelog/assistant-ui-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/assistant-ui-changelog.yml
- group: design
  href: https://artifacts.apis.io/assistant-ui/conventions/assistant-ui-conventions.yml
  title: ''
  type: Conventions
  url: conventions/assistant-ui-conventions.yml
- group: auth
  href: https://artifacts.apis.io/assistant-ui/authentication/assistant-ui-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assistant-ui-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.assistant-ui.com/docs/migrations/deprecation-policy
- group: design
  href: https://artifacts.apis.io/assistant-ui/lifecycle/assistant-ui-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/assistant-ui-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/assistant-ui/errors/assistant-ui-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/assistant-ui-problem-types.yml
- group: design
  href: https://artifacts.apis.io/assistant-ui/conformance/assistant-ui-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assistant-ui-conformance.yml
- group: other
  href: https://artifacts.apis.io/assistant-ui/overlays/assistant-ui-assistant-ui-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/assistant-ui-assistant-ui-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/assistant-ui/llms/assistant-ui-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assistant-ui-llms.txt
- group: build
  href: https://artifacts.apis.io/assistant-ui/mcp/assistant-ui-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/assistant-ui-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/assistant-ui/mcp/assistant-ui-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/assistant-ui-mcp.yml
- group: auth
  href: https://artifacts.apis.io/assistant-ui/well-known/assistant-ui-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assistant-ui-security.txt
- group: auth
  href: https://artifacts.apis.io/assistant-ui/well-known/assistant-ui-assistant-ui-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assistant-ui-assistant-ui-security.txt
- group: agent
  href: https://artifacts.apis.io/assistant-ui/well-known/assistant-ui-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assistant-ui-well-known.yml
- group: other
  href: https://artifacts.apis.io/assistant-ui/hosts/assistant-ui-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assistant-ui-hosts.yml
- group: build
  href: https://artifacts.apis.io/assistant-ui/integrations/assistant-ui-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/assistant-ui-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/assistant-ui/vendors/assistant-ui-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assistant-ui-vendors.yml
- group: build
  href: https://artifacts.apis.io/assistant-ui/packages/assistant-ui-packages.yml
  title: ''
  type: Packages
  url: packages/assistant-ui-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.assistant-ui.com/.well-known/security.txt
- group: build
  title: ''
  type: SDKs
  url: https://github.com/langchain-ai/langgraphjs/tree/main/libs/sdk
- group: company
  title: ''
  type: Website
  url: https://www.assistant-ui.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.assistant-ui.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.assistant-ui.com/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.assistant-ui.com/docs/installation
- group: company
  title: ''
  type: Blog
  url: https://www.assistant-ui.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.assistant-ui.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.assistant-ui.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/assistant-ui
- group: operate
  title: ''
  type: StatusPage
  url: https://status.assistant-ui.com
- group: start
  title: ''
  type: Login
  url: https://cloud.assistant-ui.com
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/S9dwgCNEFs
- group: operate
  title: ''
  type: Contact
  url: https://www.assistant-ui.com/contact-sales
- group: start
  title: ''
  type: Sandbox
  url: https://www.assistant-ui.com/playground
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.assistant-ui.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assistant-ui.com/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.assistant-ui.com/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/assistantui
- group: company
  title: ''
  type: Careers
  url: https://www.assistant-ui.com/careers
- group: auth
  href: https://artifacts.apis.io/assistant-ui/security/assistant-ui-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/assistant-ui-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/assistant-ui/security/assistant-ui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assistant-ui-domain-security.yml
created: '2026-12-09'
description: 'assistant-ui is a Y Combinator-backed company (founded 2024) building the open-source frontend library for AI agents: React components and runtimes for building AI chat experiences in TypeScript, with streaming, tool calls, generative UI and persistence. It integrates with runtimes such as the Vercel AI SDK, LangGraph and LangChain, and offers Assistant Cloud, a hosted service for thread persistence and chat history, alongside a playground, component registry, CLI and an MCP documentation endpoint.'
image: https://www.assistant-ui.com/api/og?variant=home
json_schemas:
- name: GetV1ProjectsRunsRun000000000000000000000000Response
  property_count: 31
  slug: assistant-ui-get-v1-projects-runs-run000000000000000000000000-response
- name: GetV1ProjectsScoresResponse
  property_count: 1
  slug: assistant-ui-get-v1-projects-scores-response
- name: GetV1ProjectsThreadsResponse
  property_count: 1
  slug: assistant-ui-get-v1-projects-threads-response
- name: GetV1ProjectsUsagePeriodResponse
  property_count: 8
  slug: assistant-ui-get-v1-projects-usage-period-response
- name: GetV1ThreadsResponse
  property_count: 1
  slug: assistant-ui-get-v1-threads-response
- name: GetV1ThreadsThread0Qzof3Jpodwr7K3Agyjn3D4UMessagesResponse
  property_count: 3
  slug: assistant-ui-get-v1-threads-thread0-qzof3-jpodwr7-k3-agyjn3-d4-umessages-response
jsonld:
- class_count: 44
  name: Assistant Ui Context
  property_count: 84
  slug: assistant-ui-context
layout: provider
mcp_servers:
- description: assistant-ui documents two MCP servers. (1) assistant-ui-docs, an open remote Streamable HTTP server at https://www.assistant-ui.com/mcp serving the documentation, examples, design components, Tap doc
  name: assistant-ui MCP servers
  slug: assistant-ui-mcp-servers
modified: '2026-12-09'
name: assistant-ui
nav: Providers
network: true
overview: 'assistant-ui is listed with 1 API on the [APIs.io](https://apis.io/) network: Assistant Cloud API. Tagged areas include Company, AI Agents, Chat, React, and TypeScript.


  The assistant-ui catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  assistant-ui''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 42 more developer resources.'
plans:
- name: assistant-ui Plans Pricing
  plan_count: 4
  slug: assistant-ui-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: assistant-ui Rate Limits
  slug: assistant-ui-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: assistant-ui API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 4
  slug: assistant-ui-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 58.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.04
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.8
    developer_ergonomics: 76.7
    discoverability: 85.0
    operational_transparency: 78.6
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
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: assistant-ui Authentication
  slug: assistant-ui-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: assistant-ui Domain Security
  slug: assistant-ui-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: assistant-ui Vulnerability Disclosure
  slug: assistant-ui-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: assistant-ui-inspect-project-runs
  slug: assistant-ui-inspect-project-runs
  url: https://artifacts.apis.io/assistant-ui/skills/assistant-ui-inspect-project-runs.md
- name: assistant-ui-persist-chat-thread
  slug: assistant-ui-persist-chat-thread
  url: https://artifacts.apis.io/assistant-ui/skills/assistant-ui-persist-chat-thread.md
slug: assistant-ui
tags:
- Company
- AI Agents
- Chat
- React
- TypeScript
- Open Source
- Generative UI
- Developer Tools
- Frontend
website: https://www.assistant-ui.com
---
