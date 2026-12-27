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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: HRUM (흐름) Agentic Access
  operation_count: 14
  slug: hrum-ai-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 2
apis:
- description: 'The partner API documented in the HRUM API guide: manseryeok, compatibility, lifetime saju, ziwei, natal chart, today, dream, tarot, personality type, AI saju reading with memory, RIDM Memory LLM chat'
  name: HRUM Saju and AI API
  slug: hrum-saju-api
- baseURL: https://api.hrum.ai
  baseurl_source: declared
  description: The Partners API from HRUM (흐름), for partners.
  name: HRUM (흐름) Partners API
  slug: hrum-ai-partners-api
artifact_total: 12
asyncapis:
- description: ''
  name: Hrum Ai Webhooks
  slug: hrum-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/hrum-ai/agentic-access/hrum-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hrum-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hrum-ai/rate-limits/hrum-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hrum-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hrum-ai/plans/hrum-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hrum-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hrum-ai/rules/hrum-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hrum-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hrum-ai/json-ld/hrum-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hrum-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hrum-ai/vocabulary/hrum-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hrum-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hrum-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hrum-ai/asyncapi/hrum-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hrum-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hrum-ai/data-model/hrum-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hrum-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/hrum-ai/cli/hrum-ai-cli.yml
  title: ''
  type: CLI
  url: cli/hrum-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/hrum-ai/conventions/hrum-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hrum-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/hrum-ai/conventions/hrum-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hrum-ai-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://hrum.ai/status.html
- group: design
  href: https://artifacts.apis.io/hrum-ai/lifecycle/hrum-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hrum-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hrum-ai/errors/hrum-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hrum-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hrum-ai/conformance/hrum-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hrum-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/hrum-ai/overlays/hrum-ai-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hrum-ai-payments-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hrum-ai/llms/hrum-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hrum-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/hrum-ai/mcp/hrum-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hrum-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hrum-ai/mcp/hrum-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hrum-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/hrum-ai/hosts/hrum-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hrum-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/hrum-ai/integrations/hrum-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hrum-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hrum-ai/vendors/hrum-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hrum-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/hrum-ai/packages/hrum-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/hrum-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/hrum-ai/packages/hrum-ai-packages.yml
  title: ''
  type: Packages
  url: packages/hrum-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/hrum-ai/authentication/hrum-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hrum-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hrum.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hrum.ai/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://hrum.ai/docs.html#getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.hrum.ai/
- group: start
  title: ''
  type: Login
  url: https://console.hrum.ai/login.html
- group: commercial
  title: ''
  type: Pricing
  url: https://hrum.ai/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hrum.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hrum.ai/terms.html
- group: operate
  title: ''
  type: Support
  url: https://hrum.ai/docs.html#support
- group: auth
  href: https://artifacts.apis.io/hrum-ai/security/hrum-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hrum-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hrum.ai/privacy.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://hrum.ai/privacy.html
created: '2026-12-24'
description: HRUM (흐름) is a Korean B2B developer platform operated by FLOAT Co., Ltd. (플로트 주식회사) that offers Korean saju (four pillars) and fortune computation APIs (manseryeok, compatibility, ziwei, astrology, dream interpretation, tarot), AI saju readings, a memory-backed LLM resale API (RIDM Memory), image generation, app hosting on RIDM Apps, the 바로 (Baro) no-code app builder, and HRUM Payments for checkout, orders, settlement data and signed seller webhooks. Usage is prepaid-credit metered in KRW, and an AI coding agent can sign a user up through a documented agent signup API and a local MCP package.
image: https://hrum.ai/assets/og-image.png?v=6
jsonld:
- class_count: 2
  name: Hrum Ai Context
  property_count: 13
  slug: hrum-ai-context
layout: provider
mcp_servers:
- description: 'Local stdio MCP server published by HRUM (FLOAT Co., Ltd.) for AI coding tools: agent signup with email approval, API key issuance written straight to .env.local, balance and usage, console management'
  name: HRUM MCP (@hrum/mcp)
  slug: hrum-mcp-hrum-mcp
modified: '2026-12-24'
name: HRUM (흐름)
nav: Providers
network: true
overview: 'HRUM (흐름) publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Partners API, and 1 more. Tagged areas include Company, Saju, Fortune Telling, Astrology, and Artificial Intelligence.


  The HRUM (흐름) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HRUM (흐름)''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 31 more developer resources.'
plans:
- name: HRUM (흐름) Plans Pricing
  plan_count: 8
  slug: hrum-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: HRUM (흐름) Rate Limits
  slug: hrum-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: HRUM (흐름) API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 1
  slug: hrum-ai-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 19.5
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 50.0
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HRUM (흐름) Authentication
  slug: hrum-ai-authentication
  summary_line: apiKey/hmac/http · 3 schemes
- kind: domain-security
  name: HRUM (흐름) Domain Security
  slug: hrum-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: hrum-agent-signup
  slug: hrum-ai-agent-signup
  url: https://artifacts.apis.io/hrum-ai/skills/hrum-ai-agent-signup.md
slug: hrum-ai
tags:
- Company
- Saju
- Fortune Telling
- Astrology
- Artificial Intelligence
- LLM
- Payments
- App Hosting
- No-Code
- MCP
- South Korea
- Webhook
website: https://hrum.ai/
---
