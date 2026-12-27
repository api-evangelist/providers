---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The AI for Service REST estate — Automation AI (bot lifecycle, NLP training, analytics, admin, data tables), Search AI (answer generation, content and chunk management, ingestion, connectors), Contact
  name: Kore.ai AI for Service Platform APIs
  slug: koreai-ai-for-service-platform-apis
- description: A stdio Model Context Protocol server, @koreai/arch-mcp-tools, that exposes the Kore.ai Agent Platform control plane to an MCP client as 45 tools across build, evaluate, optimize, debug and analyze. I
  name: Kore.ai Arch MCP Server
  slug: koreai-arch-mcp-server
- baseURL: https://agents.kore.ai
  baseurl_source: declared
  description: The Chat API from Kore.ai — 5 operation(s) for chat.
  name: Kore.ai Chat API
  phrasing_intents:
  - id: runtime.legacyChat.agent
    intent: Chat with an agent through the legacy endpoint
    question: Can I send a message to an agent through the older agent chat endpoint?
  - id: runtime.legacyChat.stream
    intent: Stream agent chat tokens via SSE (legacy)
    question: Can I stream an agent's response token by token over Server-Sent Events with the legacy endpoint?
  - id: runtime.legacyChat.complete
    intent: Get a non-streaming chat completion (legacy)
    question: Can I get a full chat completion without streaming tokens through the legacy endpoint?
  - id: runtime.legacyChat.createSession
    intent: Create a chat session (legacy)
    question: Can I create a chat session with metadata through the legacy session endpoint?
  - id: runtime.legacyChat.getUsage
    intent: Get chat usage metrics (legacy)
    question: How much chat usage has my project racked up?
  phrasing_ops: 5
  slug: koreai-chat-api
- baseURL: https://agents.kore.ai
  baseurl_source: declared
  description: The Conversation API from Kore.ai — 3 operation(s) for conversation.
  name: Kore.ai Conversation API
  phrasing_intents:
  - id: runtime.agent.chat
    intent: Chat with a deployed agent
    question: How do I send a message to a deployed agent and keep the conversation going?
  - id: runtime.agent.complete
    intent: Get a one-shot completion from an agent
    question: Can I get a single LLM completion from a deployed agent without starting a chat?
  - id: runtime.agent.stream
    intent: Stream a deployed agent's response
    question: How do I stream token deltas and trace events from a deployed agent?
  phrasing_ops: 3
  slug: koreai-conversation-api
- baseURL: https://agents.kore.ai
  baseurl_source: declared
  description: The Workflows API from Kore.ai — 4 operation(s) for workflows.
  name: Kore.ai Workflows API
  phrasing_intents:
  - id: runtime.workflow.invoke
    intent: Invoke a deployed workflow by slug
    question: How do I trigger a deployed workflow in a project environment by its slug?
  - id: runtime.workflow.execute
    intent: Execute a workflow by id
    question: Can I execute a workflow by its id instead of its slug?
  - id: runtime.workflow.getExecution
    intent: Check an async workflow execution
    question: How do I poll the status of an asynchronous workflow execution?
  - id: runtime.workflow.executeVersion
    intent: Execute a pinned workflow version
    question: Can I pin a workflow to a specific version and execute it?
  phrasing_ops: 4
  slug: koreai-workflows-api
artifact_total: 17
asyncapis:
- description: ''
  name: Koreai Webhooks
  slug: koreai-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.kore.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/koreai/overlays/koreai-abl-runtime-conversation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koreai-abl-runtime-conversation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/koreai/overlays/koreai-abl-runtime-workflows-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koreai-abl-runtime-workflows-overlay.yaml
- group: other
  href: https://artifacts.apis.io/koreai/overlays/koreai-abl-runtime-sessions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koreai-abl-runtime-sessions-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.kore.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kore.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kore.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kore.ai/ai-for-service/apis/api-list
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kore.ai/agent-platform/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.kore.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.kore.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Koredotcom
- group: start
  title: ''
  type: SignUp
  url: https://agents.kore.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kore.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kore.ai/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://github.com/Koredotcom/Public-APIs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kore.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kore.ai/
- group: auth
  href: https://artifacts.apis.io/koreai/security/koreai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/koreai-trust-center.yml
- group: design
  href: https://artifacts.apis.io/koreai/lifecycle/koreai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/koreai-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.kore.ai/ai-for-service/release-notes/deprecations
- group: operate
  href: https://artifacts.apis.io/koreai/changelog/koreai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/koreai-changelog.yml
- group: build
  href: https://artifacts.apis.io/koreai/packages/koreai-packages.yml
  title: ''
  type: Packages
  url: packages/koreai-packages.yml
- group: build
  href: https://artifacts.apis.io/koreai/packages/koreai-packages.yml
  title: ''
  type: SDKs
  url: packages/koreai-packages.yml
- group: agent
  href: https://artifacts.apis.io/koreai/mcp/koreai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/koreai-mcp.yml
- group: build
  href: https://artifacts.apis.io/koreai/mcp/koreai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/koreai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/koreai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/koreai/llms/koreai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koreai-llms.txt
- group: auth
  href: https://artifacts.apis.io/koreai/authentication/koreai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koreai-authentication.yml
- group: design
  href: https://artifacts.apis.io/koreai/conventions/koreai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/koreai-conventions.yml
- group: design
  href: https://artifacts.apis.io/koreai/conventions/koreai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/koreai-conventions.yml
- group: design
  href: https://artifacts.apis.io/koreai/errors/koreai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/koreai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/koreai/rate-limits/koreai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/koreai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/koreai/plans/koreai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koreai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/koreai/conformance/koreai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koreai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/koreai/security/koreai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koreai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/koreai/asyncapi/koreai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/koreai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/koreai/components/koreai-components.yml
  title: ''
  type: Components
  url: components/koreai-components.yml
- group: design
  href: https://artifacts.apis.io/koreai/data-model/koreai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koreai-data-model.yml
- group: start
  href: https://artifacts.apis.io/koreai/sandbox/koreai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/koreai-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/koreai/terms/koreai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/koreai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/koreai/privacy/koreai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/koreai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/koreai/eligibility/koreai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/koreai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/koreai/data-license/koreai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/koreai-data-license.yml
created: '2026-08-23'
description: Kore.ai is an enterprise conversational and agentic AI platform used to build, deploy, govern and observe AI agents for customer experience and employee experience work — contact center automation, voice AI, IT and HR service desks, agent assist, quality assurance and no-code agent orchestration. The company ships two API estates. The newer Agent Platform ("Artemis") on agents.kore.ai exposes an ABL Runtime API for chat, streaming, workflow invocation and session usage, an Agent Blueprint Language (ABL) DSL, and a 45-tool stdio MCP server (@koreai/arch-mcp-tools) that turns the platform's own control plane into agent tooling. The longer-established AI for Service estate on platform.kore.ai exposes a large REST surface across Automation AI, Search AI, Contact Center AI, Agent AI, Quality AI and Case Management, authenticated with JWT apps and governed by an assigned API-scope model. Kore.ai is headquartered in Orlando, Florida and is recognized as a Leader in the Gartner Magic
  Quadrant for Conversational AI, the Forrester Wave for Conversational AI Platforms and the Everest Group PEAK Matrix for Agentic AI Products.
finops:
- has_sources: true
  method: derived
  name: Kore.ai Finops
  primary_unit: ''
  service_category: ''
  slug: koreai-finops
  template: true
image: https://cdn.prod.website-files.com/6717a0dfaf71071a80dfce8b/68c807cb7a0e90c787610ed0_Kore.ai%20OG%20Image.jpg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring OAuth; 45 tools listed.
  name: Kore.ai MCP Server
  slug: arch-agent-platform
modified: '2026-10-06'
name: Kore.ai
nav: Providers
network: true
overview: 'Kore.ai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AI for Service Platform APIs, Chat API, Conversation API, and 2 more. Tagged areas include Company, Artificial Intelligence, Conversational AI, Agents, and Agent Platform.


  The Kore.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kore.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 37 more developer resources.'
plans:
- name: Kore.ai Plans Pricing
  plan_count: 0
  slug: koreai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Kore.ai Rate Limits
  slug: koreai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Kore.ai API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 2
  slug: koreai-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 17.9
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.12
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 53.4
    developer_ergonomics: 81.4
    discoverability: 76.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/koreai/koreai-2026-09-02T150132.png
security:
- kind: authentication
  name: Kore.ai Authentication
  slug: koreai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Kore.ai Domain Security
  slug: koreai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Kore.ai Trust Center
  slug: koreai-trust-center
  summary_line: SOC 2 Type 2, PCI DSS, ISO/IEC 27001:2022, GDPR, CCPA, EU AI Act, DESC Cloud Service Provider
skill_count: 3
skills:
- name: arch-platform
  slug: koreai-arch-platform
  url: https://artifacts.apis.io/koreai/skills/koreai-arch-platform.md
- name: koreai-invoke-deployed-agent
  slug: koreai-invoke-deployed-agent
  url: https://artifacts.apis.io/koreai/skills/koreai-invoke-deployed-agent.md
- name: koreai-invoke-workflow
  slug: koreai-invoke-workflow
  url: https://artifacts.apis.io/koreai/skills/koreai-invoke-workflow.md
slug: koreai
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Agents
- Agent Platform
- Contact Center
- Customer Experience
- Employee Experience
- Voice
- Automation
- MCP
- Enterprise Software
website: https://www.kore.ai/
---
