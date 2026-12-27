---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Use /.well-known/x402-listing for the complete endpoint catalog, including each resource's schema, example, use cases, freshness, and accepted payment options. This OpenAPI document describes the prim
  name: Saylor Innovations API
  slug: main-api
- description: Open, permissionless marketplace and discovery layer for AI agents — APIs, MCP tools, datasets and x402-payable services. No account or API key required for any read endpoint. Wire-compatible with Coi
  name: Saylor Innovations Bazaar API
  slug: bazaar-api
- description: Use /.well-known/x402-listing for the complete endpoint catalog, including each resource's schema, example, use cases, freshness, and accepted payment options. This OpenAPI document describes the prim
  name: Saylor Innovations x402 API
  slug: x402-api
- baseURL: https://saylorinnovations.com
  baseurl_source: declared
  description: Use /.well-known/x402-listing for the complete endpoint catalog, including each resource's schema, example, use cases, freshness, price, and accepted payment options. This OpenAPI document describes t
  name: Saylor Innovations Agent API API
  slug: saylor-innovations-agent-api-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/saylorinnovations-com/rate-limits/saylorinnovations-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saylorinnovations-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saylorinnovations-com/plans/saylorinnovations-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saylorinnovations-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/saylorinnovations-com/rules/saylorinnovations-com-rules.yml
  title: ''
  type: Spectral
  url: rules/saylorinnovations-com-rules.yml
- group: design
  href: https://artifacts.apis.io/saylorinnovations-com/vocabulary/saylorinnovations-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saylorinnovations-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saylorinnovations-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/saylorinnovations-com/authentication/saylorinnovations-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saylorinnovations-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/saylorinnovations-com/errors/saylorinnovations-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saylorinnovations-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saylorinnovations-com/conformance/saylorinnovations-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saylorinnovations-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saylorinnovations-com/llms/saylorinnovations-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saylorinnovations-com-llms.txt
- group: other
  href: https://artifacts.apis.io/saylorinnovations-com/a2a/saylorinnovations-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/saylorinnovations-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/saylorinnovations-com/mcp/saylorinnovations-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/saylorinnovations-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/saylorinnovations-com/hosts/saylorinnovations-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saylorinnovations-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saylorinnovations-com/vendors/saylorinnovations-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saylorinnovations-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saylorinnovations.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saylorinnovations.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://saylorinnovations.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://saylorinnovations.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://saylorinnovations.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/saylorinnovations-com/security/saylorinnovations-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saylorinnovations-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saylorinnovations.com/
created: '2026-10-30'
description: Saylor Innovations is a digital services firm that designs, builds, and hosts custom websites for small businesses across the United States. Their offerings include rapid website development (most builds live in three weeks), automation solutions, and AI integration to streamline business processes. They also provide a product called Propz, a tip‑jar platform that enables creators to receive direct on‑chain payments via Solana or Base networks, charging a transparent 1 % platform fee. The company focuses on delivering high‑quality, scalable web experiences while empowering creators with modern payment tools.
image: 'data:image/jpeg;base64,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

  '
layout: provider
mcp_servers:
- description: Remote MCP server at saylorinnovations.com.
  name: saylorinnovations-com MCP Server
  slug: saylorinnovations-com-mcp-yml
modified: '2026-10-30'
name: saylorinnovations-com
nav: Providers
network: true
overview: 'saylorinnovations-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Saylor Innovations Agent API API, and 3 more. Tagged areas include Web Development, Automation, AI Integration, Small Business, and Digital Services.


  The saylorinnovations-com catalog on APIs.io includes 1 Spectral governance ruleset.


  saylorinnovations-com''s developer surface includes authentication, pricing, documentation, API reference, and 16 more developer resources.'
plans:
- name: saylorinnovations-com Plans Pricing
  plan_count: 11
  slug: saylorinnovations-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: saylorinnovations-com Rate Limits
  slug: saylorinnovations-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: saylorinnovations-com API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: saylorinnovations-com-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.62
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.0
    catalog_earned_first_party: 20.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 19.7
    contract_quality: 28.6
    developer_ergonomics: 26.0
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/saylorinnovations-com/saylorinnovations-com-2026-11-03T142744.png
security:
- kind: authentication
  name: saylorinnovations-com Authentication
  slug: saylorinnovations-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: saylorinnovations-com Domain Security
  slug: saylorinnovations-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: saylorinnovations-com-agents
  slug: AGENTS
  url: https://artifacts.apis.io/saylorinnovations-com/skills/AGENTS.md
- name: saylorinnovations-com-bazaar
  slug: saylorinnovations-com-bazaar-skill
  url: https://artifacts.apis.io/saylorinnovations-com/skills/saylorinnovations-com-bazaar-skill.md
- name: saylorinnovations-com-main
  slug: saylorinnovations-com-main-skill
  url: https://artifacts.apis.io/saylorinnovations-com/skills/saylorinnovations-com-main-skill.md
- name: saylorinnovations-com-x402
  slug: saylorinnovations-com-x402-skill
  url: https://artifacts.apis.io/saylorinnovations-com/skills/saylorinnovations-com-x402-skill.md
slug: saylorinnovations-com
tags:
- Web Development
- Automation
- AI Integration
- Small Business
- Digital Services
website: https://saylorinnovations.com/
---
