---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The You.com Search API returns real-time web search results tailored for AI agents and LLMs, with controls for freshness, category, and result shape.
  name: You.com Search API
  slug: search-api
- description: The Contents API extracts clean, structured page content from one or many URLs, returning text suitable for downstream LLM consumption.
  name: You.com Contents API
  slug: contents-api
- description: The Research API orchestrates multi-step web research to produce ranked, cited responses to complex questions. It is benchmarked at the top of DeepSearchQA.
  name: You.com Research API
  slug: research-api
- description: The Finance Research API specializes in financial intelligence, returning sourced answers to investment and markets questions. Ranked first on FinSearchComp.
  name: You.com Finance Research API
  slug: finance-research-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/you-com/finops/you-com-finops.yml
  title: ''
  type: FinOps
  url: finops/you-com-finops.yml
- group: operate
  href: https://artifacts.apis.io/you-com/rate-limits/you-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/you-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/you-com/plans/you-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/you-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/you-com/security/you-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/you-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/you-com/security/you-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/you-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://you.com
- group: docs
  title: ''
  type: Documentation
  url: https://you.com/docs
- group: company
  title: ''
  type: Blog
  url: https://you.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YouCom
- group: commercial
  title: ''
  type: Pricing
  url: https://you.com/platform
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.you.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.you.com/privacy-policy/
- group: other
  title: ''
  type: X
  url: https://x.com/youdotcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/youdotcom
created: '2026-05-23'
description: You.com runs an AI search and chat product alongside a developer platform that exposes web search APIs designed for AI systems, agents, and LLMs. The platform offers Search, Web Search, Contents, News, Smart, Research, and Finance Research APIs for grounding LLMs in real-time web data. You.com publishes benchmark wins on DeepSearchQA and FinSearchComp and targets 300ms p99 latency with 99.99% uptime and SOC 2 enterprise controls. APIs use X-API-Key authentication and a Python SDK is available. Free trial access is provided through the platform dashboard with enterprise options including zero data retention.
finops:
- has_sources: false
  method: generated
  name: You.com Finops
  primary_unit: ''
  service_category: API
  slug: you-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/you-com.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.you.com over HTTP.
  name: You.com MCP Server
  slug: you-com
modified: '2026-05-23'
name: You.com
nav: Providers
network: true
overview: 'You.com is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Search, AI Search, LLM, AI Agents, and Research.


  You.com''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: You.com Plans Pricing
  plan_count: 1
  slug: you-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: You.com Rate Limits
  slug: you-com-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 26.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 80.0
    operational_transparency: 42.9
  previous_composite: 27.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: You.com Domain Security
  slug: you-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: You.com Vulnerability Disclosure
  slug: you-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: you-com
tags:
- Search
- AI Search
- LLM
- AI Agents
- Research
- News
- Finance
- Web Index
- Real-Time
- SOC 2
website: https://you.com
---
