---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 13
  name: Anchor Browser Agentic Access
  operation_count: 123
  slug: anchorbrowser-agentic-access
  summary_line: 123 operations · 72 acting · 13 human-in-the-loop
api_count: 1
apis:
- description: The Anchor Browser REST API exposes cloud browser sessions for AI agents. It covers session lifecycle (create, async create, status, end, list history), batch session creation (up to 5,000 simultaneou
  name: Anchor Browser API
  slug: anchor-browser-api
- description: A Model Context Protocol server (hosted and open-source) that lets MCP-compatible AI clients drive Anchor Browser sessions as tools.
  name: Anchor Browser MCP Server
  slug: anchor-browser-mcp
- description: LangChain-ready tools that wrap Anchor Browser-powered browser actions for use inside LangChain and LangGraph agent workflows.
  name: LangChain Anchor Browser Tools
  slug: anchor-browser-langchain
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  description: The Agentic capabilities API from Anchor Browser — 3 operation(s) for agentic capabilities.
  name: Anchor Browser Agentic capabilities API
  slug: anchorbrowser-agentic-capabilities-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 1
  description: The AI Tools API from Anchor Browser — 2 operation(s) for ai tools.
  name: Anchor Browser AI Tools API
  slug: anchorbrowser-ai-tools-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 4
  description: The Applications API from Anchor Browser — 6 operation(s) for applications.
  name: Anchor Browser Applications API
  slug: anchorbrowser-applications-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 1
  description: The Batch Sessions API from Anchor Browser — 3 operation(s) for batch sessions.
  name: Anchor Browser Batch Sessions API
  slug: anchorbrowser-batch-sessions-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 1
  description: The Billing API from Anchor Browser — 1 operation(s) for billing.
  name: Anchor Browser Billing API
  slug: anchorbrowser-billing-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 3
  description: The Browser Sessions API from Anchor Browser — 10 operation(s) for browser sessions.
  name: Anchor Browser Sessions API
  slug: anchorbrowser-browser-sessions-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 0
  description: The Certificates API from Anchor Browser — 2 operation(s) for certificates.
  name: Anchor Browser Certificates API
  slug: anchorbrowser-certificates-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  description: The Event Coordination API from Anchor Browser — 2 operation(s) for event coordination.
  name: Anchor Browser Event Coordination API
  slug: anchorbrowser-event-coordination-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 0
  description: The Extensions API from Anchor Browser — 2 operation(s) for extensions.
  name: Anchor Browser Extensions API
  slug: anchorbrowser-extensions-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  description: The Identities API from Anchor Browser — 2 operation(s) for identities.
  name: Anchor Browser Identities API
  slug: anchorbrowser-identities-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 1
  description: The Integrations API from Anchor Browser — 2 operation(s) for integrations.
  name: Anchor Browser Integrations API
  slug: anchorbrowser-integrations-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  description: The OS Level Control API from Anchor Browser — 14 operation(s) for os level control.
  name: Anchor Browser OS Level Control API
  slug: anchorbrowser-os-level-control-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 1
  description: The Profiles API from Anchor Browser — 2 operation(s) for profiles.
  name: Anchor Browser Profiles API
  slug: anchorbrowser-profiles-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  description: The Session Recordings API from Anchor Browser — 5 operation(s) for session recordings.
  name: Anchor Browser Session Recordings API
  slug: anchorbrowser-session-recordings-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  description: The Tasks API from Anchor Browser — 2 operation(s) for tasks.
  name: Anchor Browser Tasks API
  slug: anchorbrowser-tasks-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  conformant_ops: 5
  description: The Tasks (Legacy) API from Anchor Browser — 11 operation(s) for tasks (legacy).
  name: Anchor Browser Tasks (Legacy) API
  slug: anchorbrowser-tasks-legacy-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: spec
  description: The Tools API from Anchor Browser — 4 operation(s) for tools.
  name: Anchor Browser Tools API
  slug: anchorbrowser-tools-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: declared
  description: The Agent Access API from Anchor Browser — 3 operation(s) for agent access.
  name: Anchor Browser Agent Access API
  slug: anchorbrowser-agent-access-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: declared
  description: The Volume Files API from Anchor Browser — 6 operation(s) for volume files.
  name: Anchor Browser Volume Files API
  slug: anchorbrowser-volume-files-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Volumes API from Anchor Browser — 3 operation(s) for volumes.
  name: Anchor Browser Volumes API
  slug: anchorbrowser-volumes-api
- baseURL: https://api.anchorbrowser.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Webhooks API from Anchor Browser — 5 operation(s) for webhooks.
  name: Anchor Browser Webhooks API
  slug: anchorbrowser-webhooks-api
artifact_total: 74
collections:
- collection_type: open
  name: AnchorBrowser Agentic capabilities API
  slug: open-anchorbrowser-agentic-capabilities-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities AI Tools API
  slug: open-anchorbrowser-ai-tools-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Applications API
  slug: open-anchorbrowser-applications-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Batch Sessions API
  slug: open-anchorbrowser-batch-sessions-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Billing API
  slug: open-anchorbrowser-billing-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Browser Sessions API
  slug: open-anchorbrowser-browser-sessions-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Certificates API
  slug: open-anchorbrowser-certificates-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Event Coordination API
  slug: open-anchorbrowser-event-coordination-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Extensions API
  slug: open-anchorbrowser-extensions-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Identities API
  slug: open-anchorbrowser-identities-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Integrations API
  slug: open-anchorbrowser-integrations-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities OS Level Control API
  slug: open-anchorbrowser-os-level-control-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Profiles API
  slug: open-anchorbrowser-profiles-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Session Recordings API
  slug: open-anchorbrowser-session-recordings-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Tasks API
  slug: open-anchorbrowser-tasks-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Tasks (Legacy) API
  slug: open-anchorbrowser-tasks-legacy-api
- collection_type: open
  name: AnchorBrowser Agentic capabilities Tools API
  slug: open-anchorbrowser-tools-api
- collection_type: open
  name: AnchorBrowser API
  slug: open-anchorbrowser
common:
- group: start
  href: https://artifacts.apis.io/anchorbrowser/well-known/anchorbrowser-api-onboarding.json
  title: API Onboarding Descriptor (derived from a recorded agent onboarding, 2026-12-25)
  type: APIOnboarding
  url: well-known/anchorbrowser-api-onboarding.json
- group: auth
  title: Operation Certification (live-call conformance, 18 operations, 2026-12-25)
  type: Certification
  url: https://artifacts.apis.io/anchorbrowser/certification/status.yml
- group: design
  href: https://artifacts.apis.io/anchorbrowser/json-ld/anchorbrowser-agent-onboarding-howto.jsonld
  title: 'HowTo: read a web page with Anchor Browser as an AI agent, with one human approval'
  type: JSONLD
  url: json-ld/anchorbrowser-agent-onboarding-howto.jsonld
- group: design
  href: https://artifacts.apis.io/anchorbrowser/json-ld/anchorbrowser-agent-onboarding-faq.jsonld
  title: 'FAQ: agent onboarding with Anchor Browser'
  type: JSONLD
  url: json-ld/anchorbrowser-agent-onboarding-faq.jsonld
- group: agent
  href: https://artifacts.apis.io/anchorbrowser/skills/anchorbrowser-agent-web-task-over-mcp.md
  title: 'Skill: run a web task over Anchor''s MCP server with a device-flow token'
  type: AgentSkill
  url: skills/anchorbrowser-agent-web-task-over-mcp.md
- group: other
  href: https://artifacts.apis.io/anchorbrowser/capabilities/anchorbrowser-capability-edges.yml
  title: Anchor Browser Business Capability Map
  type: CapabilityMap
  url: capabilities/anchorbrowser-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/anchorbrowser/plans/anchorbrowser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anchorbrowser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anchorbrowser/rate-limits/anchorbrowser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anchorbrowser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anchorbrowser/finops/anchorbrowser-finops.yml
  title: ''
  type: FinOps
  url: finops/anchorbrowser-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.anchorbrowser.io/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/anchorbrowser/langchain-anchorbrowser/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/anchorbrowser/langchain-anchorbrowser/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/anchorbrowser/agentic-access/anchorbrowser-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anchorbrowser-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anchorbrowser/security/anchorbrowser-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anchorbrowser-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anchorbrowser/security/anchorbrowser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchorbrowser-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anchorbrowser/authentication/anchorbrowser-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anchorbrowser-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://anchorbrowser.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anchorbrowser.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anchorbrowser.io/quickstart/use-via-sdk
- group: auth
  title: ''
  type: Authentication
  url: https://docs.anchorbrowser.io
- group: start
  title: ''
  type: Signup
  url: https://app.anchorbrowser.io
- group: start
  title: ''
  type: Console
  url: https://app.anchorbrowser.io/playground
- group: company
  title: ''
  type: Blog
  url: https://anchorbrowser.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anchorbrowser.io
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.anchorbrowser.io
- group: build
  title: Anchor Browser SDKs (Stainless-generated)
  type: SDKs
  url: https://docs.anchorbrowser.io/quickstart/use-via-sdk
- group: build
  title: LangChain Anchor Browser Tools
  type: GitHubRepository
  url: https://github.com/anchorbrowser/langchain-anchorbrowser
- group: agent
  title: BrowserMCP
  type: MCPServer
  url: https://browsermcp.com
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.anchorbrowser.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/anchorbrowser/terms/anchorbrowser-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anchorbrowser-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/anchorbrowser/data-license/anchorbrowser-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anchorbrowser-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anchorbrowser/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anchorbrowser/anchorbrowser-plugin
created: '2026-05-23'
description: Anchor Browser is an AI-native cloud browser infrastructure platform that lets AI agents interact with the web the same way a human would. It provides hosted, isolated Chromium sessions ("Anchor Chromium"), built-in stealth and bot-evasion tuning, an authentication layer (OmniConnect) for managing logged-in user credentials, a built-in enterprise VPN, residential and sticky-IP proxies, a Web Action Cache that hardens flaky workflows into deterministic code, and a REST API plus SDKs for Playwright, Puppeteer, MCP, LangChain, and CrewAI. The platform is positioned as the sandbox runtime for agentic browser automation.
features:
- description: Hosted, isolated Chromium sessions ("Anchor Chromium") allocated on demand and torn down per task, no local browser setup needed.
  name: Cloud Browser Sessions
- description: Humanized Chromium fork tuned to be recognized as legitimate by major bot-protection systems.
  name: Stealth and Bot Evasion
- description: Manages user credentials and authentication lifecycles so agents can operate inside logged-in surfaces.
  name: OmniConnect Authentication
- description: Built-in enterprise VPN for routing browser traffic over trusted networks.
  name: Anchor VPN
- description: Built-in residential proxy rotation, geo-targeting, and dedicated sticky IPs.
  name: Residential and Sticky IPs
- description: Captures repeatable workflows as deterministic code so previously flaky automations become reliable.
  name: Web Action Cache
- description: Natural-language task execution against Claude, Gemini, and OpenAI, plus first-party MCP, LangChain, and CrewAI integrations.
  name: AI Agent Integration
- description: Existing Playwright and Puppeteer code can target Anchor sessions without code changes.
  name: Playwright and Puppeteer Support
- description: Per-session video recording with pause/resume and bidirectional file upload/download.
  name: Recording and File I/O
finops:
- has_sources: false
  method: generated
  name: Anchor Browser Finops
  primary_unit: ''
  service_category: API
  slug: anchorbrowser-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anchorbrowser.png
integrations:
- description: Hosted and open-source MCP servers let any MCP-compatible client use Anchor Browser as a tool.
  name: Model Context Protocol (MCP)
- description: First-party LangChain tools wrap Anchor actions for use in LangChain and LangGraph agents.
  name: LangChain
- description: Integration for orchestrating multi-agent crews on top of Anchor sessions.
  name: CrewAI
- description: Drop-in target for existing Playwright and Puppeteer automation code.
  name: Playwright and Puppeteer
- description: Integration with Cloudflare's signed-agent / Web Bot Auth scheme so Anchor sessions are recognized as legitimate agent traffic.
  name: Cloudflare Web Bot Auth
- description: Available for procurement via AWS Marketplace.
  name: AWS Marketplace
jsonld:
- class_count: 0
  name: Anchorbrowser Agent Onboarding Faq Context
  property_count: 0
  slug: anchorbrowser-agent-onboarding-faq
- class_count: 0
  name: Anchorbrowser Agent Onboarding Howto Context
  property_count: 0
  slug: anchorbrowser-agent-onboarding-howto
layout: provider
mcp_servers:
- description: ''
  name: Anchor Browser MCP Server
  slug: https-browsermcp-com
- description: Remote MCP server at api.anchorbrowser.io over HTTP.
  name: Anchor Browser MCP Server
  slug: anchorbrowser
modified: '2026-09-16'
name: Anchor Browser
nav: Providers
network: true
overview: 'Anchor Browser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agentic capabilities API, AI Tools API, Applications API, and 21 more. Tagged areas include Browser Infrastructure, AI Agents, Cloud Browser, Browser Automation, and Sandbox.


  The Anchor Browser catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Anchor Browser''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, developer console, engineering blog, and 26 more developer resources.'
plans:
- name: Anchor Browser Plans Pricing
  plan_count: 1
  slug: anchorbrowser-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Anchor Browser Rate Limits
  slug: anchorbrowser-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Anchor Browser API Rules
  rule_count: 64
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 13
  slug: anchorbrowser-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: base
      contribution: -4.64
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 46.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 28
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 63.7
    developer_ergonomics: 64.4
    discoverability: 66.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 0.0
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/anchorbrowser/anchorbrowser-2026-06-20T171955.png
security:
- kind: authentication
  name: Anchor Browser Authentication
  slug: anchorbrowser-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Anchor Browser Domain Security
  slug: anchorbrowser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Anchor Browser Trust Center
  slug: anchorbrowser-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 1
skills:
- name: anchorbrowser-agent-web-task-over-mcp
  slug: anchorbrowser-agent-web-task-over-mcp
  url: https://artifacts.apis.io/anchorbrowser/skills/anchorbrowser-agent-web-task-over-mcp.md
slug: anchorbrowser
tags:
- Browser Infrastructure
- AI Agents
- Cloud Browser
- Browser Automation
- Sandbox
- Stealth Browser
- MCP
use_cases:
- description: Give AI agents a real browser to navigate sites that lack APIs, submit forms, and extract data.
  name: Agentic Web Automation
- description: Automate operations behind login flows (banking, SaaS dashboards, internal portals) without storing credentials on developer laptops.
  name: Authenticated Workflow Automation
- description: Run up to 5,000 simultaneous sessions with rotating residential IPs and built-in captcha handling.
  name: Web Scraping at Scale
- description: Give frontier model agents a safe, isolated browser to operate in without exposing the user's machine.
  name: AI Agent Sandbox
website: https://www.anchorbrowser.io/
---
