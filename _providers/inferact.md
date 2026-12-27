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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://inferact.ai/
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/Inferact
- group: company
  title: ''
  type: Twitter
  url: https://x.com/inferact
- group: auth
  href: https://artifacts.apis.io/inferact/security/inferact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inferact-domain-security.yml
created: '2026-07-17'
description: Inferact is an AI inference infrastructure startup founded by the creators and core maintainers of vLLM, the most popular open-source LLM inference engine. Its mission is to grow vLLM as the world's AI inference engine and to make serving AI models effortless — as simple as spinning up a serverless database — by optimizing inference performance across diverse hardware, supporting emerging model architectures (mixture-of-experts, multimodal, and agentic), and expanding accelerator compatibility while keeping all optimizations flowing back to the open-source community. vLLM supports 500+ model architectures across 200+ accelerator types with 2,000+ contributors. This profile was surfaced as a venture-portfolio lead and enriched with verifiable public identity and domain-security signals; the company does not yet publish a public API, developer portal, or specification.
image: https://inferact.ai/og-image.jpg
layout: provider
modified: '2026-07-19'
name: Inferact
nav: Providers
network: true
overview: Inferact is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Inference, and Infrastructure.
random_paper: 4
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/inferact/inferact-2026-07-25T222352.png
security:
- kind: domain-security
  name: Inferact Domain Security
  slug: inferact-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: inferact
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Inference
- Infrastructure
- Open Source
- Model Serving
website: https://inferact.ai/
---
