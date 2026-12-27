---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Yutori Agentic Access
  operation_count: 29
  slug: yutori-agentic-access
  summary_line: 29 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.yutori.com
  baseurl_source: declared
  description: The Browsing API from Yutori — 3 operation(s) for browsing.
  name: Yutori Browsing API
  phrasing_intents:
  - id: agent_run_endpoint_v1_browsing_tasks_post
    intent: Run a browsing task
    question: How do I get a website navigation agent to fill a form for me?
  - id: list_browsing_tasks_v1_browsing_tasks_get
    intent: List my browsing tasks
    question: Which browsing tasks have I launched?
  - id: get_agent_run_status_v1_browsing_tasks__id__get
    intent: Check a browsing task's status
    question: Has my browsing task finished yet?
  - id: get_task_trajectory_v1_browsing_tasks__id__trajectory_get
    intent: Download a browsing task's trajectory
    question: Can I download the step-by-step actions a browsing agent took?
  phrasing_ops: 4
  slug: yutori-browsing-api
- baseURL: https://api.yutori.com
  baseurl_source: declared
  description: The Chat Completions API from Yutori — 1 operation(s) for chat completions.
  name: Yutori Chat Completions API
  phrasing_intents:
  - id: create_chat_completion_v1_chat_completions_post
    intent: Get a chat completion
    question: How do I get a chat completion from the browser navigator?
  phrasing_ops: 1
  slug: yutori-chat-completions-api
- baseURL: https://api.yutori.com
  baseurl_source: declared
  description: The Health API from Yutori — 1 operation(s) for health.
  name: Yutori Health API
  phrasing_intents:
  - id: health_v1_health_get
    intent: Check the service health
    question: Is the Yutori service up right now?
  phrasing_ops: 1
  slug: yutori-health-api
- baseURL: https://api.yutori.com
  baseurl_source: declared
  description: The Research API from Yutori — 2 operation(s) for research.
  name: Yutori Research API
  phrasing_intents:
  - id: create_research_task_v1_research_tasks_post
    intent: Launch a one-time web research task
    question: How do I ask Yutori to research something on the web for me?
  - id: list_research_tasks_v1_research_tasks_get
    intent: List my research tasks
    question: Which research tasks have I started?
  - id: get_research_task_status_v1_research_tasks__task_id__get
    intent: Get a research task's status and results
    question: Has my research task finished and what did it find?
  phrasing_ops: 3
  slug: yutori-research-api
- baseURL: https://api.yutori.com
  baseurl_source: declared
  description: The Scouting API from Yutori — 16 operation(s) for scouting.
  name: Yutori Scouting API
  phrasing_intents:
  - id: get_all_updates_api_v1_scouting_updates_get
    intent: List all scouting updates over a time range
    question: How do I see every update across all my scouts between two dates?
  - id: get_updates_api_v1_scouting_tasks__scout_id__updates_get
    intent: List updates for one scout
    question: What updates has a specific scout produced?
  - id: get_usage_v1_usage_get
    intent: Get usage statistics and rate limits
    question: How many scouts am I running and what are my rate limits?
  - id: create_scout_task_v1_scouting_tasks_post
    intent: Create a new scout
    question: How do I set up a new scout to monitor something?
  - id: get_scouts_v1_scouting_tasks_get
    intent: List my scouting tasks
    question: Which scouts am I running?
  - id: edit_scout_v1_scouting_tasks__scout_id__put
    intent: Replace a scout's query and settings
    question: How do I change the query and settings of an existing scout?
  - id: patch_scout_v1_scouting_tasks__scout_id__patch
    intent: Change some fields of an existing scout
    question: Can I change just the output interval of a scout without resending its query?
  - id: get_scout_detail_v1_scouting_tasks__scout_id__get
    intent: Get a scout's details
    question: What is the query and settings of a specific scout?
  phrasing_ops: 20
  slug: yutori-scouting-api
artifact_total: 19
asyncapis:
- description: ''
  name: Yutori Webhooks
  slug: yutori-webhooks
collections:
- collection_type: open
  name: Fast Browsing API
  slug: open-yutori-browsing-api
- collection_type: open
  name: Fast Browsing Chat Completions API
  slug: open-yutori-chat-completions-api
- collection_type: open
  name: Fast Browsing Health API
  slug: open-yutori-health-api
- collection_type: open
  name: Fast Browsing Research API
  slug: open-yutori-research-api
- collection_type: open
  name: Fast Browsing Scouting API
  slug: open-yutori-scouting-api
common:
- group: commercial
  href: https://artifacts.apis.io/yutori/plans/yutori-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yutori-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/yutori/overlays/yutori-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yutori-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.yutori.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yutori.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.yutori.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yutori.com/llm-quickstart
- group: auth
  href: https://artifacts.apis.io/yutori/authentication/yutori-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yutori-authentication.yml
- group: build
  href: https://artifacts.apis.io/yutori/packages/yutori-packages.yml
  title: ''
  type: SDKs
  url: packages/yutori-packages.yml
- group: build
  href: https://artifacts.apis.io/yutori/packages/yutori-packages.yml
  title: ''
  type: Packages
  url: packages/yutori-packages.yml
- group: agent
  href: https://artifacts.apis.io/yutori/mcp/yutori-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yutori-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yutori/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/yutori/well-known/yutori-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yutori-well-known.yml
- group: agent
  href: https://artifacts.apis.io/yutori/llms/yutori-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yutori-llms.txt
- group: design
  href: https://artifacts.apis.io/yutori/conventions/yutori-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yutori-conventions.yml
- group: design
  href: https://artifacts.apis.io/yutori/errors/yutori-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yutori-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yutori/data-model/yutori-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yutori-data-model.yml
- group: design
  href: https://artifacts.apis.io/yutori/conformance/yutori-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yutori-conformance.yml
- group: design
  href: https://artifacts.apis.io/yutori/lifecycle/yutori-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yutori-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/yutori/lifecycle/yutori-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yutori-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yutori/asyncapi/yutori-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yutori-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/yutori/agentic-access/yutori-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yutori-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yutori/security/yutori-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yutori-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.yutori.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.yutori.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yutori.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yutori.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://yutori.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yutori-ai
- group: operate
  title: ''
  type: Support
  url: mailto:api@yutori.com
- group: company
  title: ''
  type: Website
  url: https://yutori.com
- group: commercial
  href: https://artifacts.apis.io/yutori/terms/yutori-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yutori-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yutori/privacy/yutori-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yutori-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yutori/eligibility/yutori-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yutori-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yutori/ai-preferences/yutori-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yutori-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yutori/data-license/yutori-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yutori-data-license.yml
created: '2026-07-17'
description: 'Yutori builds AI web agents delivered as an API. Its Navigator (n1.5) computer-use model drives cloud browsers to navigate, click, type, and extract structured data, and is OpenAI Chat Completions compatible. Scouts are always-on agents that monitor the web and alert on changes; the Research API runs one-time multi-source web research; and a hosted MCP server exposes the same capabilities over the Model Context Protocol. Founded in 2024 by former Meta AI researchers and backed by Radical Ventures and Felicis, Yutori is strongly agent-native: API-key bearer auth, published llms.txt, agent Skills, an RFC 9727 API catalog, and OAuth resource metadata. Pay-as-you-go pricing with $5 in free credits.'
finops:
- has_sources: true
  method: derived
  name: Yutori Finops
  primary_unit: 1 million input tokens
  service_category: ''
  slug: yutori-finops
  template: false
image: https://yutori.com/icon-512.png
layout: provider
mcp_servers:
- description: Create and manage Yutori Scouts and run Research and Browsing web-agent tasks via the Yutori API.
  name: Yutori MCP Server
  slug: com-yutori-yutori-mcp
modified: '2026-07-21'
name: Yutori
nav: Providers
network: true
overview: 'Yutori publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Browsing API, Chat Completions API, Health API, and 2 more. Tagged areas include Company, Artificial Intelligence, Agents, Browser Automation, and Web Monitoring.


  The Yutori catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Yutori''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, signup flow, engineering blog, and 28 more developer resources.'
plans:
- name: Yutori Plans Pricing
  plan_count: 10
  slug: yutori-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Yutori API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: yutori-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 17.9
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.6
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yutori/yutori-2026-08-17T083028.png
security:
- kind: authentication
  name: Yutori Authentication
  slug: yutori-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Yutori Domain Security
  slug: yutori-domain-security
  summary_line: DMARC
skill_count: 1
skills:
- name: yutori-api
  slug: yutori-api
  url: https://artifacts.apis.io/yutori/skills/yutori-api.md
slug: yutori
tags:
- Company
- Artificial Intelligence
- Agents
- Browser Automation
- Web Monitoring
- Research
- MCP
- LLM
- Foundation Models
website: https://yutori.com
---
