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
- group: other
  href: https://artifacts.apis.io/preload/hosts/preload-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/preload-hosts.yml
- group: other
  href: https://artifacts.apis.io/preload/vendors/preload-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/preload-vendors.yml
- group: auth
  href: https://artifacts.apis.io/preload/security/preload-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preload-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preload.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/preloadbionics
- group: other
  title: ''
  type: X
  url: https://x.com/PreloadAI
coverage:
  checked: '2026-12-23'
  detail: Preload sells EMG/tactile capture hardware kits and the EMGSuite-v1 dataset (sample hosted on Hugging Face as preload-bionics); preload.ai links no docs, developer portal, API reference or contract, and api.preload.ai did not answer.
  evidence:
  - status: 200
    url: https://preload.ai/
  - status: 200
    url: https://preload.ai/dataset/
  - status: 200
    url: https://preload.ai/hardware/
  - status: 404
    url: https://preload.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Preload is a Y Combinator-backed (F26) robotics data company that builds wearable multimodal capture hardware (EMG bands, tactile sensing gloves and a head-mounted stereo camera recorded in millisecond sync) and uses it to collect synchronized video, touch, force and muscle-activation data of human hand skill for frontier AI labs, robotics companies, surgeons and industrial teams. It sells capture kits and the EMGSuite-v1 dataset, with a public one-hour sample on Hugging Face (preload-bionics). Its site publishes no developer documentation, API reference or machine-readable contract.
layout: provider
modified: '2026-12-23'
name: Preload
nav: Providers
network: true
overview: Preload is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Embodied AI, Training Data, and Wearables.
random_paper: 23
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Preload Domain Security
  slug: preload-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: preload
tags:
- Company
- Robotics
- Embodied AI
- Training Data
- Wearables
- Sensors
- EMG
- Datasets
website: https://preload.ai
---
