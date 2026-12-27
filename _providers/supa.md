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
  url: https://supa.so
- group: company
  title: ''
  type: Blog
  url: https://blog.supa.so
- group: auth
  href: https://artifacts.apis.io/supa/security/supa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/supa/llms/supa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supa-llms.txt
created: '2026-07-17'
description: SUPA is an AI data infrastructure company that helps machine learning teams build high-quality training datasets through a blend of technology and expert human annotation. It delivers data labeling and curation services spanning RLHF, LLM training, semantic segmentation, image classification, and medical imaging annotation, drawing on domain-expert networks across healthcare, manufacturing, robotics, agriculture, design, and industrial sectors. SUPA claims annotation accuracy above 95% and delivery of over one million data points per week. It publishes datasets on Hugging Face and is backed by 500 Global. As of enrichment, SUPA exposes no public developer API, SDK, MCP server, or /.well-known/ discovery surface — engagement is through its sales/contact channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supa.png
layout: provider
modified: '2026-07-21'
name: SUPA
nav: Providers
network: true
overview: 'SUPA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Labeling, Data Annotation, Training Data, and Machine Learning.


  SUPA''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.89
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supa/supa-2026-09-02T161154.png
security:
- kind: domain-security
  name: SUPA Domain Security
  slug: supa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supa
tags:
- Company
- Data Labeling
- Data Annotation
- Training Data
- Machine Learning
- Artificial Intelligence
- Data Curation
- RLHF
- Computer Vision
website: https://supa.so
---
