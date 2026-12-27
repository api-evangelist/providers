---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/devv/plans/devv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devv-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://devv.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.devv.ai/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.devv.ai/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://devv.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://hub.devv.ai/login
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/BxNTkUzEnG
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/devv-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://hub.devv.ai/changelog
- group: operate
  href: https://artifacts.apis.io/devv/changelog/devv-changelog.yml
  title: Devv changelog (structured)
  type: ChangeLog
  url: changelog/devv-changelog.yml
- group: agent
  href: https://artifacts.apis.io/devv/llms/devv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devv-llms.txt
- group: auth
  href: https://artifacts.apis.io/devv/security/devv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devv-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devv.ai/tools
created: '2026-07-17'
description: 'Devv (devv.ai) is an AI coding agent and instant-backend platform that lets indie builders, small teams, and non-technical creators ship full-stack, AI-powered web applications from natural-language prompts. It began as a developer-focused AI search engine and was rebuilt as Devv 2.0 into a no-code app builder with a three-step workflow. The platform pairs code generation with built-in backend integrations — authentication, database, email, LLM chat, image and audio generation — plus third-party connectors such as OpenRouter, Replicate, and ElevenLabs, alongside web search and web reader tooling. Devv is a product company rather than a public API provider: it publishes docs, a dated changelog, and an llms.txt, but exposes no public REST API, OpenAPI specification, SDKs, or hosted MCP server at this time. Backed by DCM Ventures.'
image: https://devv.ai/en/opengraph-image.png
layout: provider
modified: '2026-07-18'
name: Devv
nav: Providers
network: true
overview: 'Devv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Artificial Intelligence, AI Coding Agents, and Developer Tools.


  Devv''s developer surface includes documentation, getting-started guide, pricing, support, changelog, and 8 more developer resources.'
plans:
- name: Devv Plans Pricing
  plan_count: 7
  slug: devv-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/devv/devv-2026-07-25T211830.png
security:
- kind: domain-security
  name: Devv Domain Security
  slug: devv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: devv
tags:
- Company
- Frontier Tech
- Artificial Intelligence
- AI Coding Agents
- Developer Tools
- Application Development
- No-Code
- Backend-as-a-Service
- Coding Agents
- Startups
website: https://devv.ai/
---
