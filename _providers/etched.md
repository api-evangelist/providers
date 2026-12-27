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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/etched/security/etched-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/etched-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/etched/security/etched-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etched-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.etched.com
- group: other
  title: ''
  type: ProductPage
  url: https://www.etched.com/announcing-etched
- group: company
  title: ''
  type: Careers
  url: https://www.etched.com/careers
- group: company
  title: ''
  type: Blog
  url: https://www.etched.com/blog
- group: company
  title: ''
  type: Press
  url: https://www.eenewseurope.com/en/startup-etched-raises-us120m-to-bet-on-transformer-only-asic/
- group: company
  title: ''
  type: Press
  url: https://www.startupresearcher.com/news/etched-raises-usd500-million-to-challenge-nvidia-with-ai-chip-sohu
- group: company
  title: ''
  type: Press
  url: https://theaiworld.org/news/etcheds-500m-sohu-chip-takes-aim-at-nvidia
- group: other
  title: ''
  type: TechnicalOverview
  url: https://awesomeagents.ai/hardware/etched-sohu/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/etched-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Etched
created: '2026-05-23'
description: Etched is an AI hardware company building Sohu, a transformer-only ASIC designed to accelerate inference for large language models by hard-wiring the transformer architecture directly into silicon. Etched markets Sohu as an alternative to general-purpose GPUs for transformer inference, claiming order-of-magnitude throughput improvements on models such as Llama 70B when deployed in eight-chip server configurations. The chip is fabricated on TSMC's 4nm process with 144 GB of HBM3E per package. As of mid-2026 Etched has raised more than 625 million dollars at a 5 billion dollar valuation but has not yet shipped Sohu to customers in volume, and there is no public Etched API or developer surface. This profile is company-and-product-only and intentionally has an empty apis list.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/etched.png
layout: provider
modified: '2026-05-23'
name: Etched
nav: Providers
network: true
overview: 'Etched is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Hardware, ASIC, Transformer, Inference, and Accelerator.


  Etched''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 6.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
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
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/etched/etched-2026-06-20T180831.png
security:
- kind: domain-security
  name: Etched Domain Security
  slug: etched-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Etched Vulnerability Disclosure
  slug: etched-vulnerability-disclosure
  summary_line: no policy recorded
slug: etched
tags:
- AI Hardware
- ASIC
- Transformer
- Inference
- Accelerator
- Silicon
- Pre-Launch
- Data Center
website: https://www.etched.com
---
