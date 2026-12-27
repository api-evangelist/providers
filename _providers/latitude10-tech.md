---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: latitude10-tech Agentic Access
  operation_count: 24
  slug: latitude10-tech-agentic-access
  summary_line: 24 operations
api_count: 3
apis:
- baseURL: https://latitude10.tech
  baseurl_source: declared
  description: How well AI agents will use an API, from its OpenAPI spec.
  name: latitude10-tech Agent readiness API
  phrasing_intents:
  - id: getAgentReadinessReport
    intent: Score an OpenAPI spec for AI agents
    question: How well would AI agents use my OpenAPI spec?
  phrasing_ops: 1
  slug: latitude10-tech-agent-readiness-api
- baseURL: https://latitude10.tech
  baseurl_source: declared
  description: Design systems in the DESIGN.md format, delivered as a download link.
  name: latitude10-tech Design packs API
  phrasing_intents:
  - id: buyDesignPackLedger
    intent: Buy the Ledger design pack (unlimited projects)
    question: Can I buy the Ledger design pack for use across all my projects?
  - id: buyDesignPackLedgerProject
    intent: Buy the Ledger design pack for one project
    question: How do I license Ledger for a single project?
  - id: buyDesignPackTerminal
    intent: Buy the Terminal design pack (unlimited projects)
    question: Can I buy the Terminal design pack for every project I build?
  - id: buyDesignPackTerminalProject
    intent: Buy the Terminal design pack for one project
    question: How do I license Terminal for a single project?
  - id: buyDesignPackAtelier
    intent: Buy the Atelier design pack
    question: What does the Atelier design pack contain for portfolios and newsletters?
  - id: buyDesignPackAtelierProject
    intent: Buy the Atelier design pack for one project
    question: How do I license Atelier for a single project?
  - id: buyDesignPackMeridian
    intent: Buy the Meridian design pack (unlimited projects)
    question: Can I buy the Meridian design pack for every project I build?
  - id: buyDesignPacksBundle
    intent: Buy all three design packs
    question: Can I buy the Ledger, Terminal and Atelier packs together?
  phrasing_ops: 8
  slug: latitude10-tech-design-packs-api
- baseURL: https://latitude10.tech
  baseurl_source: declared
  description: Source-code kits for building and running AI agents, delivered as a download link.
  name: latitude10-tech Developer kits API
  phrasing_intents:
  - id: buyStarterKit
    intent: Buy the Ruby on Rails starter kit
    question: Can I get a Rails scaffold with a Next.js frontend and Supabase database?
  - id: buyAgentPaymentsKit
    intent: Buy the Node.js agent payments kit
    question: How do I let AI agents pay for my API or MCP server?
  - id: buyAgentProductionKit
    intent: Buy the Node.js agent production kit
    question: What do I need to run my agent in production?
  - id: buyMcpServerKit
    intent: Buy the Node.js MCP server kit
    question: Can I turn my existing API into an MCP server?
  - id: buyAgentGateway
    intent: Buy the Node.js agent gateway
    question: Can I gate every tool call an agent makes through one YAML policy file?
  - id: buyAgentSpendGuard
    intent: Buy the Node.js agent spend guard
    question: How do I stop my agents from spending my wallet?
  - id: buyAgentTraceKit
    intent: Buy the Node.js agent trace kit
    question: Can I see every step an agent took, what it cost and why it stopped?
  - id: buyAgentEvalKit
    intent: Buy the Node.js agent eval kit
    question: Can I test what my agent does, not just what it says?
  phrasing_ops: 15
  slug: latitude10-tech-developer-kits-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/latitude10-tech/agentic-access/latitude10-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/latitude10-tech-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/latitude10-tech/rate-limits/latitude10-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/latitude10-tech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/latitude10-tech/plans/latitude10-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/latitude10-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/latitude10-tech/rules/latitude10-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/latitude10-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/latitude10-tech/json-ld/latitude10-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/latitude10-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/latitude10-tech/vocabulary/latitude10-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/latitude10-tech-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/latitude10-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/latitude10-tech/data-model/latitude10-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/latitude10-tech-data-model.yml
- group: operate
  href: https://artifacts.apis.io/latitude10-tech/changelog/latitude10-tech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/latitude10-tech-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://latitude10.tech/security
- group: design
  href: https://artifacts.apis.io/latitude10-tech/errors/latitude10-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/latitude10-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/latitude10-tech/conformance/latitude10-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latitude10-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/latitude10-tech/llms/latitude10-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latitude10-tech-llms.txt
- group: build
  href: https://artifacts.apis.io/latitude10-tech/mcp/latitude10-tech-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/latitude10-tech-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/latitude10-tech/mcp/latitude10-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/latitude10-tech-mcp.yml
- group: auth
  href: https://artifacts.apis.io/latitude10-tech/well-known/latitude10-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latitude10-tech-security.txt
- group: auth
  href: https://artifacts.apis.io/latitude10-tech/well-known/latitude10-tech-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latitude10-tech-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/latitude10-tech/well-known/latitude10-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latitude10-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/latitude10-tech/hosts/latitude10-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latitude10-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/latitude10-tech/vendors/latitude10-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latitude10-tech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latitude10.tech/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.latitude10.tech/
- group: auth
  title: ''
  type: Security
  url: https://latitude10.tech/security
- group: start
  title: ''
  type: Sandbox
  url: https://latitude10.tech/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://latitude10.tech/platform/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latitude10.tech/privacy
- group: start
  title: ''
  type: Login
  url: https://latitude10.tech/workspace/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.latitude10.tech/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.latitude10.tech/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.latitude10.tech/
- group: docs
  title: ''
  type: APIReference
  url: https://latitude10.tech/llms.txt
- group: auth
  href: https://artifacts.apis.io/latitude10-tech/security/latitude10-tech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/latitude10-tech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/latitude10-tech/security/latitude10-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/latitude10-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/latitude10-tech/security/latitude10-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latitude10-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latitude10.tech/
- group: operate
  title: ''
  type: Support
  url: https://latitude10.tech/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/latitude10
- group: commercial
  title: ''
  type: Pricing
  url: https://latitude10.tech/
- group: commercial
  href: https://artifacts.apis.io/latitude10-tech/terms/latitude10-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latitude10-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latitude10-tech/privacy/latitude10-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latitude10-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latitude10-tech/eligibility/latitude10-tech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latitude10-tech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/latitude10-tech/ai-preferences/latitude10-tech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/latitude10-tech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/latitude10-tech/data-license/latitude10-tech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/latitude10-tech-data-license.yml
created: '2026-10-30'
description: 'Latitude 10 is an API platform: one OpenAPI file becomes a versioned registry, a hosted API reference with a client, docs for people and AI agents, TypeScript and Python SDKs, and a hosted MCP server. It’s built by Jorge Ortega at October Moon LLC. The platform offers a free tier and a Pro subscription, enabling developers to publish, version, and monetize their APIs with AI agent integration.'
finops:
- has_sources: true
  method: derived
  name: latitude10-tech Finops
  primary_unit: subscription
  service_category: ''
  slug: latitude10-tech-finops
  template: false
image: https://latitude10.tech/og/home.jpg
jsonld:
- class_count: 1
  name: Latitude10 Tech Context
  property_count: 1
  slug: latitude10-tech-context
layout: provider
mcp_servers:
- description: Remote MCP server at latitude10.tech.
  name: latitude10-tech MCP Server
  slug: latitude10-tech-mcp-yml
modified: '2026-10-30'
name: latitude10-tech
nav: Providers
network: true
overview: 'latitude10-tech publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Agent readiness API, Design packs API, and Developer kits API. Tagged areas include API Platform, MCP, Developer Tools, AI Agents, and OpenAPI.


  The latitude10-tech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  latitude10-tech''s developer surface includes changelog, sandbox, getting-started guide, documentation, API reference, support, pricing, and 36 more developer resources.'
plans:
- name: latitude10-tech Plans Pricing
  plan_count: 4
  slug: latitude10-tech-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: latitude10-tech Rate Limits
  slug: latitude10-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: latitude10-tech API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: latitude10-tech-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.47
  coverage:
    artifact_dirs: 39
    catalog_earned: 73.8
    catalog_earned_first_party: 20.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 52.8
    discoverability: 90.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/latitude10-tech/latitude10-tech-2026-11-03T134706.png
security:
- kind: authentication
  name: latitude10-tech Authentication
  slug: latitude10-tech-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: latitude10-tech Domain Security
  slug: latitude10-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: latitude10-tech Vulnerability Disclosure
  slug: latitude10-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: latitude10-tech Trust Center
  slug: latitude10-tech-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: check-agent-readiness
  slug: latitude10-tech-check-agent-readiness
  url: https://artifacts.apis.io/latitude10-tech/skills/latitude10-tech-check-agent-readiness.md
slug: latitude10-tech
tags:
- API Platform
- MCP
- Developer Tools
- AI Agents
- OpenAPI
website: https://latitude10.tech/
---
