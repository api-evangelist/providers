---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://llmtest.io/blog/pricing-ai-feature-2026
- group: operate
  title: ''
  type: ChangeLog
  url: https://llmtest.io/releases
- group: agent
  href: https://artifacts.apis.io/llmtest-io/llms/llmtest-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llmtest-io-llms.txt
- group: other
  href: https://artifacts.apis.io/llmtest-io/hosts/llmtest-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/llmtest-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/llmtest-io/security/llmtest-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llmtest-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llmtest.io/
- group: company
  title: ''
  type: Blog
  url: https://llmtest.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://llmtest.io/blog/rss.xml
- group: company
  title: ''
  type: About
  url: https://llmtest.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llmtest.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llmtest.io/terms
- group: other
  title: ''
  type: AITransparency
  url: https://llmtest.io/about
coverage:
  checked: '2026-12-25'
  detail: The LLMTest API proxy and its accounts were shut down on 2026-11-09 (llmtest.io/v1 and /api now return a 410 JSON notice), leaving an editorial model-review site whose npm/registry MCP server (llmtest-mcp 0.6.1) calls endpoints that no longer exist.
  evidence:
  - status: 410
    url: https://llmtest.io/v1
  - status: 410
    url: https://llmtest.io/api
  - status: 200
    url: https://llmtest.io/privacy
  - status: 301
    url: https://llmtest.io/docs
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: LLMTest (llmtest.io), operated by PixelGrid, is an independent publication that reviews new AI models as they ship (LLMs, decision models, voice, image and video), runs blind two-way judged head-to-heads, and keeps "best model for the task" picks and a model price and capability comparison current. It formerly ran an LLM API proxy with a benchmarking service and a stdio MCP server (llmtest-mcp on npm); that API was shut down on 2026-11-09 and its endpoints now answer 410 Gone.
image: https://llmtest.io/og-default.png
layout: provider
modified: '2026-12-25'
name: LLMTest
nav: Providers
network: true
overview: 'LLMTest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Benchmarks, and Publication.


  LLMTest''s developer surface includes pricing, changelog, engineering blog, and 9 more developer resources.'
plans:
- name: LLMTest Plans Pricing
  plan_count: 0
  slug: llmtest-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: LLMTest Rate Limits
  slug: llmtest-io-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LLMTest Domain Security
  slug: llmtest-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: llmtest-io
tags:
- Company
- Artificial Intelligence
- LLM
- Benchmarks
- Publication
- Model Comparison
website: https://llmtest.io/
---
