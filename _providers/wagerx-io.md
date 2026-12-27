---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, anonymous, stateless streamable-HTTP MCP server (protocol 2025-06-18) exposing 12 read-only tools over casino audit evidence, regulatory intelligence and the Agentic Gambling Index; tools/call
  name: Wagie MCP Server
  slug: wagie-mcp-server
- description: 'A2A JSON-RPC endpoint accepting A2A 1.0 SendMessage and 0.3.0 message/send for bounded iGaming and regulatory questions; discovered through a signed Agent Card at /.well-known/agent-card.json (graded '
  name: Wagie A2A Agent
  slug: wagie-a2a-agent
- baseURL: https://wagerx.io/mcp
  baseurl_source: declared
  conformant_ops: 1
  description: The A2a API from WagerX — 1 operation(s) for a2a.
  name: WagerX A2a API
  phrasing_intents:
  - id: getWagieA2ADiscovery
    intent: Get Wagie A2A discovery details
    question: What A2A versions does Wagie support?
  - id: sendWagieA2AMessage
    intent: Ask Wagie a question over A2A
    question: Can I ask Wagie a question using A2A JSON-RPC?
  phrasing_ops: 2
  slug: wagerx-io-a2a-api
- baseURL: https://wagerx.io/mcp
  baseurl_source: declared
  conformant_ops: 1
  description: The Audit API from WagerX — 2 operation(s) for audit.
  name: WagerX Audit API
  phrasing_intents:
  - id: getAllCasinoAudits
    intent: List all audited crypto casinos
    question: Which crypto casinos have Wagie forensic audits?
  - id: getCasinoAudit
    intent: Get a crypto casino's forensic audit
    question: What does Wagie's forensic audit say about a specific crypto casino?
  phrasing_ops: 2
  slug: wagerx-io-audit-api
- baseURL: https://wagerx.io/mcp
  baseurl_source: declared
  description: The Mcp API from WagerX — 1 operation(s) for mcp.
  name: WagerX MCP API
  phrasing_intents:
  - id: callWagieMCP
    intent: Call Wagie MCP tools or list prompts
    question: Can I list the prompts available to Wagie?
  phrasing_ops: 1
  slug: wagerx-io-mcp-api
- baseURL: https://wagerx.io/mcp
  baseurl_source: declared
  conformant_ops: 1
  description: The News API from WagerX — 1 operation(s) for news.
  name: WagerX News API
  phrasing_intents:
  - id: getLatestNews
    intent: Get the latest gaming and regulatory news
    question: What are the newest casino audit reports and gaming news?
  phrasing_ops: 1
  slug: wagerx-io-news-api
- baseURL: https://wagerx.io/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Regulatory Intel API from WagerX — 1 operation(s) for regulatory intel.
  name: WagerX Regulatory Intel API
  phrasing_intents:
  - id: getRegulatoryIntel
    intent: Get crypto gambling regulatory intelligence
    question: Has a country banned crypto gambling recently?
  phrasing_ops: 1
  slug: wagerx-io-regulatory-intel-api
- baseURL: https://wagerx.io/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Slot Index API from WagerX — 1 operation(s) for slot index.
  name: WagerX Slot Index API
  phrasing_intents:
  - id: getSlotHypeIndex
    intent: Get AI-generated slot hype scores
    question: What is the latest hype score for a new slot release?
  phrasing_ops: 1
  slug: wagerx-io-slot-index-api
- baseURL: https://wagerx.io/mcp
  baseurl_source: declared
  conformant_ops: 1
  description: The Trump Index API from WagerX — 1 operation(s) for trump index.
  name: WagerX Trump Index API
  phrasing_intents:
  - id: getTrumpCryptoIndex
    intent: Get the Trump Crypto Index score
    question: How bullish or bearish is Donald Trump on cryptocurrency right now?
  phrasing_ops: 1
  slug: wagerx-io-trump-index-api
- baseURL: https://wagerx.io/mcp
  baseurl_source: declared
  conformant_ops: 5
  description: The .well Known API from WagerX — 5 operation(s) for .well known.
  name: WagerX .well Known API
  phrasing_intents:
  - id: getWagieManifest
    intent: Get the Wagie discovery contract
    question: What does the Wagie agent card and manifest say about its focus and safety boundaries?
  - id: getWagieAgentCard
    intent: Get the Wagie A2A agent card
    question: Where is the canonical Wagie agent card?
  - id: getLegacyWagieAgentCard
    intent: Get the legacy Wagie agent card alias
    question: Is there a legacy agent card alias for Wagie?
  - id: getWagieHealth
    intent: Check bounded Wagie health
    question: Is Wagie currently healthy?
  - id: getWagieConformance
    intent: Check Wagie conformance observations
    question: Which conformance checks does Wagie run?
  phrasing_ops: 5
  slug: wagerx-io-well-known-api
artifact_total: 22
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://wagerx.io/agent-gateway
- group: company
  title: ''
  type: Website
  url: https://wagerx.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wagerx.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://wagerx.io/agent-gateway
- group: docs
  title: ''
  type: APIReference
  url: https://wagerx.io/agent-gateway
- group: operate
  title: ''
  type: Support
  url: https://wagerx.io/contact-us
- group: company
  title: ''
  type: About
  url: https://wagerx.io/about-us
- group: company
  title: ''
  type: Blog
  url: https://wagerx.io/news
- group: company
  title: ''
  type: BlogRSS
  url: https://wagerx.io/rss.xml
- group: company
  title: ''
  type: Press
  url: https://wagerx.io/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wagerx.io/privacy-policy
- group: other
  title: ''
  type: Methodology
  url: https://wagerx.io/methodology
- group: agent
  href: https://artifacts.apis.io/wagerx-io/llms/wagerx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wagerx-io-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://wagerx.io/llms.txt
- group: agent
  href: https://artifacts.apis.io/wagerx-io/well-known/wagerx-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wagerx-io-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wagerx-io/well-known/wagerx-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wagerx-io-security.txt
- group: auth
  title: ''
  type: SecurityTxt
  url: https://wagerx.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/wagerx-io/security/wagerx-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wagerx-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wagerx-io/security/wagerx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wagerx-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wagerx-io/security/wagerx-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wagerx-io-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/wagerx-io/a2a/wagerx-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wagerx-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/wagerx-io/mcp/wagerx-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wagerx-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/wagerx-io/mcp/wagerx-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wagerx-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wagerx-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wagerx-io/conformance/wagerx-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wagerx-io-conformance.yml
- group: auth
  href: https://artifacts.apis.io/wagerx-io/authentication/wagerx-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wagerx-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/wagerx-io/conventions/wagerx-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wagerx-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/wagerx-io/lifecycle/wagerx-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wagerx-io-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://wagerx.io/tech/status
- group: commercial
  href: https://artifacts.apis.io/wagerx-io/plans/wagerx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wagerx-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wagerx-io/rate-limits/wagerx-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wagerx-io-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/wagerx-io/packages/wagerx-io-packages.yml
  title: ''
  type: Packages
  url: packages/wagerx-io-packages.yml
- group: other
  title: ''
  type: AITransparency
  url: https://wagerx.io/wagerx-ai-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://wagerx.io/report-content
- group: other
  href: https://artifacts.apis.io/wagerx-io/regulatory/wagerx-io-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/wagerx-io-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/wagerx-io/overlays/wagerx-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wagerx-io-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/wagerx-io/errors/wagerx-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wagerx-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wagerx-io/data-model/wagerx-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wagerx-io-data-model.yml
- group: other
  href: https://artifacts.apis.io/wagerx-io/privacy/wagerx-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wagerx-io-privacy-policy.yml
created: '2026-09-19'
description: 'WagerX is an independent crypto-casino audit lab and gambling regulatory intelligence publisher founded in 2018 by Andreas Ericsson. It runs real-money deposit and withdrawal tests on 40+ crypto casinos, tracks enforcement actions from ~40 gambling regulators, and publishes the results as a free, anonymous, read-only API surface: a REST feed set described by an OpenAPI 3.1 document, the "Wagie" agent exposed over both A2A JSON-RPC and MCP streamable-HTTP with every answer wrapped in an Ed25519-signed evidence envelope, a separate "Tech Concierge" MCP/A2A agent, and an Agentic Gambling Index cataloguing other providers'' MCP servers and A2A agents.'
finops:
- has_sources: true
  method: derived
  name: WagerX Finops
  primary_unit: ''
  service_category: ''
  slug: wagerx-io-finops
  template: true
image: https://wagerx.io/static/images/wagerx-og-default.png
layout: provider
mcp_servers:
- description: WagerX operates FOUR first-party remote MCP servers on its apex domain, all anonymous (no API key), all stateless streamable-HTTP JSON-RPC at protocol version 2025-06-18, all rate-limited at 30 reques
  name: WagerX MCP Server
  slug: wagerx-io-mcp-yml
- description: ''
  name: WagerX MCP Server
  slug: mcp
modified: '2026-09-19'
name: WagerX
nav: Providers
network: true
overview: 'WagerX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including A2a API, Audit API, MCP API, and 7 more. Tagged areas include Company, Gambling, iGaming, Casinos, and Regulatory Intelligence.


  The WagerX catalog on APIs.io includes 1 Spectral governance ruleset.


  WagerX''s developer surface includes pricing, documentation, API reference, support, engineering blog, authentication, and 33 more developer resources.'
plans:
- name: WagerX Plans Pricing
  plan_count: 1
  slug: wagerx-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: WagerX Rate Limits
  slug: wagerx-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: WagerX API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: wagerx-io-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.88
  coverage:
    artifact_dirs: 32
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 57.9
    developer_ergonomics: 45.9
    discoverability: 86.7
    operational_transparency: 42.9
  previous_composite: 50.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wagerx-io/wagerx-io-2026-10-11T133232.png
security:
- kind: authentication
  name: WagerX Authentication
  slug: wagerx-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: WagerX Domain Security
  slug: wagerx-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: WagerX Vulnerability Disclosure
  slug: wagerx-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: wagerx-ask-wagie-a2a
  slug: wagerx-io-ask-wagie-a2a
  url: https://artifacts.apis.io/wagerx-io/skills/wagerx-io-ask-wagie-a2a.md
- name: wagerx-casino-audit-lookup
  slug: wagerx-io-casino-audit-lookup
  url: https://artifacts.apis.io/wagerx-io/skills/wagerx-io-casino-audit-lookup.md
- name: wagerx-regulatory-intelligence
  slug: wagerx-io-regulatory-intelligence
  url: https://artifacts.apis.io/wagerx-io/skills/wagerx-io-regulatory-intelligence.md
slug: wagerx-io
tags:
- Company
- Gambling
- iGaming
- Casinos
- Regulatory Intelligence
- Compliance
- Cryptocurrency
- Agents
- MCP
- A2A
- Research
website: https://wagerx.io/
---
