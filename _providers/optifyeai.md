---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/optifyeai/well-known/optifyeai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optifyeai-well-known.yml
- group: other
  href: https://artifacts.apis.io/optifyeai/hosts/optifyeai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/optifyeai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/optifyeai/security/optifyeai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optifyeai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optifye.ai
- group: operate
  title: ''
  type: Support
  url: https://www.optifye.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.optifye.ai/insights
coverage:
  checked: '2026-12-23'
  detail: Optifye's Framer site and sitemap carry no developer docs, API reference, pricing or llms.txt and sell only through "Book a demo"; the only machine surfaces are unadvertised hosts found by certificate log -- api.optifye.ai answering {"status":"ok"} and executor.optifye.ai, a self-hosted instance of the third-party "Executor" tool-execution platform whose /mcp returns 401 -- neither of which Optifye documents or offers to integrators.
  evidence:
  - status: 200
    url: https://www.optifye.ai
  - status: 200
    url: https://www.optifye.ai/sitemap.xml
  - status: 404
    url: https://www.optifye.ai/pricing
  - status: 404
    url: https://www.optifye.ai/llms.txt
  - status: 401
    url: https://executor.optifye.ai/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Optifye (a product of Consonants Inc., backed by Y Combinator) is a vision-AI platform for manufacturers that uses AI cameras to monitor manual factory processes in real time: operator efficiency, cycle times, line throughput and SOP adherence, with efficiency analytics and SOP monitoring for shop-floor visibility. It is sold through demos and publishes no public API or developer documentation.'
image: https://framerusercontent.com/images/K3UYDNKB0mFAo3JCW3CvQ7rh1hw.png
layout: provider
modified: '2026-12-23'
name: Optifye
nav: Providers
network: true
overview: 'Optifye is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Computer Vision, Artificial Intelligence, and Industrial AI.


  Optifye''s developer surface includes support, engineering blog, and 4 more developer resources.'
plans:
- name: Optifye Plans Pricing
  plan_count: 0
  slug: optifyeai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Optifye Rate Limits
  slug: optifyeai-rate-limits
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Optifye Domain Security
  slug: optifyeai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: optifyeai
tags:
- Company
- Manufacturing
- Computer Vision
- Artificial Intelligence
- Industrial AI
- Process Monitoring
website: https://www.optifye.ai
---
