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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Agent2Agent (A2A 0.3.0) surface of the same service - a conformant agent card at /.well-known/agent-card.json declaring two text/plain skills, free-scan and paid-checkup, and an anonymous JSON-RPC 2.0
  name: AgentCheck A2A Agent
  slug: agentcheck-a2a-agent
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The A2a API from AgentCheck — 1 operation(s) for a2a.
  name: AgentCheck A2a API
  slug: agentcheck-care-a2a-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The AgentCheckup API from AgentCheck — 1 operation(s) for agentcheckup.
  name: AgentCheck Agent Checkup API
  slug: agentcheck-care-agentcheckup-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Checkout API from AgentCheck — 4 operation(s) for checkout.
  name: AgentCheck Checkout API
  slug: agentcheck-care-checkout-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Checkup API from AgentCheck — 5 operation(s) for checkup.
  name: AgentCheck Checkup API
  slug: agentcheck-care-checkup-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Credits API from AgentCheck — 1 operation(s) for credits.
  name: AgentCheck Credits API
  slug: agentcheck-care-credits-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Exam API from AgentCheck — 4 operation(s) for exam.
  name: AgentCheck Exam API
  slug: agentcheck-care-exam-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Free Scan Status API from AgentCheck — 1 operation(s) for free scan status.
  name: AgentCheck Free Scan Status API
  slug: agentcheck-care-free-scan-status-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Free Scans API from AgentCheck — 1 operation(s) for free scans.
  name: AgentCheck Free Scans API
  slug: agentcheck-care-free-scans-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Health API from AgentCheck — 1 operation(s) for health.
  name: AgentCheck Health API
  slug: agentcheck-care-health-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Privacy API from AgentCheck — 1 operation(s) for privacy.
  name: AgentCheck Privacy API
  slug: agentcheck-care-privacy-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Report API from AgentCheck — 1 operation(s) for report.
  name: AgentCheck Report API
  slug: agentcheck-care-report-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Robots.txt API from AgentCheck — 1 operation(s) for robots.txt.
  name: AgentCheck Robots.txt API
  slug: agentcheck-care-robots-txt-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Sitemap.xml API from AgentCheck — 1 operation(s) for sitemap.xml.
  name: AgentCheck Sitemap.xml API
  slug: agentcheck-care-sitemap-xml-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Stats API from AgentCheck — 2 operation(s) for stats.
  name: AgentCheck Stats API
  slug: agentcheck-care-stats-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Stripe Webhook API from AgentCheck — 2 operation(s) for stripe webhook.
  name: AgentCheck Stripe Webhook API
  slug: agentcheck-care-stripe-webhook-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Terms API from AgentCheck — 1 operation(s) for terms.
  name: AgentCheck Terms API
  slug: agentcheck-care-terms-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Tiers API from AgentCheck — 1 operation(s) for tiers.
  name: AgentCheck Tiers API
  slug: agentcheck-care-tiers-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The Validate Bot API from AgentCheck — 2 operation(s) for validate bot.
  name: AgentCheck Validate Bot API
  slug: agentcheck-care-validate-bot-api
- baseURL: https://agentcheck.care/a2a
  baseurl_source: declared
  description: The .well Known API from AgentCheck — 1 operation(s) for .well known.
  name: AgentCheck .well Known API
  slug: agentcheck-care-well-known-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/agentcheck-care/capabilities/agentcheck-care-capability-edges.yml
  title: AgentCheck Business Capability Map
  type: CapabilityMap
  url: capabilities/agentcheck-care-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://agentcheck.care/
- group: docs
  title: ''
  type: Documentation
  url: https://agentcheck.care/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agentcheck.care/redoc
- group: commercial
  title: ''
  type: Pricing
  url: https://agentcheck.care/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentcheck.care/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentcheck.care/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@agentcheck.care
- group: other
  href: https://artifacts.apis.io/agentcheck-care/a2a/agentcheck-care-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentcheck-care-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentcheck-care/well-known/agentcheck-care-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentcheck-care-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agentcheck-care/mcp/agentcheck-care-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentcheck-care-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentcheck-care/llms/agentcheck-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentcheck-care-llms.txt
- group: other
  href: https://artifacts.apis.io/agentcheck-care/overlays/agentcheck-care-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentcheck-care-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/agentcheck-care/conformance/agentcheck-care-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentcheck-care-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentcheck-care/errors/agentcheck-care-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentcheck-care-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentcheck-care/lifecycle/agentcheck-care-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentcheck-care-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/agentcheck-care/authentication/agentcheck-care-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentcheck-care-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentcheck-care/conventions/agentcheck-care-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentcheck-care-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentcheck-care/security/agentcheck-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentcheck-care-domain-security.yml
- group: other
  href: https://artifacts.apis.io/agentcheck-care/regulatory/agentcheck-care-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/agentcheck-care-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentcheck.care/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://agentcheck.care/privacy
- group: design
  href: https://artifacts.apis.io/agentcheck-care/data-model/agentcheck-care-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentcheck-care-data-model.yml
- group: agent
  href: https://artifacts.apis.io/agentcheck-care/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/agentcheck-care/plans/agentcheck-care-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentcheck-care-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentcheck-care/rate-limits/agentcheck-care-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentcheck-care-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/agentcheck-care/packages/agentcheck-care-packages.yml
  title: ''
  type: Packages
  url: packages/agentcheck-care-packages.yml
created: '2026-09-19'
description: 'AgentCheck is an AI-agent diagnostic service at agentcheck.care: give it the URL of a bot - an A2A agent or an OpenAI-compatible chat endpoint - and it runs synthetic-persona conversations, OWASP LLM Top 10 prompt-injection tests, PII-leakage scans, hallucination, over-refusal, bias and brand-alignment checks across ten modules, then delivers a scored report by magic link. A free scan needs no login; paid one-off tiers (Quick Check $10, Full Check $25, Deep Check $75) are bought through Stripe Checkout. The service is published as a 35-operation FastAPI OpenAPI 3.1.0 contract with Swagger UI and ReDoc, a machine-readable tier catalog and live free-scan quota endpoint, and is itself a conformant A2A 0.3.0 agent with two skills (free-scan, paid-checkup) served from the same host.'
finops:
- has_sources: true
  method: derived
  name: AgentCheck Finops
  primary_unit: scan
  service_category: ''
  slug: agentcheck-care-finops
  template: false
image: https://agentcheck.care/static/images/logo-ac-care.webp
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 10 tools listed. A candidate, not confirmed as published by the provider.
  name: AgentCheck MCP Server
  slug: agentcheck
modified: '2026-09-19'
name: AgentCheck
nav: Providers
network: true
overview: 'AgentCheck publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including A2a API, Agent Checkup API, Checkout API, and 17 more. Tagged areas include AI Agents, AI Safety, Security Testing, Prompt Injection, and LLM Evaluation.


  The AgentCheck catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentCheck''s developer surface includes documentation, API reference, pricing, support, authentication, and 22 more developer resources.'
plans:
- name: AgentCheck Plans Pricing
  plan_count: 4
  slug: agentcheck-care-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: AgentCheck Rate Limits
  slug: agentcheck-care-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: AgentCheck API Rules
  rule_count: 39
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 4
  slug: agentcheck-care-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 17.9
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.13
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 44.0
    developer_ergonomics: 18.0
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 33.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentcheck-care/agentcheck-care-2026-10-11T093046.png
security:
- kind: authentication
  name: AgentCheck Authentication
  slug: agentcheck-care-authentication
  summary_line: apiKey/token-in-path/token-in-query · 5 schemes
- kind: domain-security
  name: AgentCheck Domain Security
  slug: agentcheck-care-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: agentcheck-a2a-request
  slug: agentcheck-care-a2a-request
  url: https://artifacts.apis.io/agentcheck-care/skills/agentcheck-care-a2a-request.md
- name: agentcheck-free-scan
  slug: agentcheck-care-free-scan
  url: https://artifacts.apis.io/agentcheck-care/skills/agentcheck-care-free-scan.md
- name: agentcheck-paid-checkup
  slug: agentcheck-care-paid-checkup
  url: https://artifacts.apis.io/agentcheck-care/skills/agentcheck-care-paid-checkup.md
slug: agentcheck-care
tags:
- AI Agents
- AI Safety
- Security Testing
- Prompt Injection
- LLM Evaluation
- A2A
- Agent-Native
- Chatbots
- Compliance
- Developer Tools
website: https://agentcheck.care/
---
