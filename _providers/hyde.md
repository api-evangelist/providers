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
- group: auth
  href: https://artifacts.apis.io/hyde/security/hyde-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyde-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hyde.ai/
- group: company
  title: ''
  type: Blog
  url: https://hyde.ai/blog
- group: other
  title: ''
  type: Product
  url: https://hyde.ai/product
created: '2026-07-17'
description: Hyde is an enterprise AI platform that partners with organizations to turn their proprietary data and institutional expertise into specialized reasoning models. Its integrated workbench spans environment and data preparation, a synthetic data engine for building simulation training environments, GPU-optimized training pipelines, trajectory engineering, and a tightly coupled inference-training loop for continuous improvement. Hyde positions custom, domain-specific models that keep enterprise data private while claiming superior agent accuracy and up to 10x lower inference cost and latency versus frontier models. It is a sales-led enterprise engagement (portfolio company of bain-capital-ventures and general-catalyst) that does not currently publish a public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyde.png
layout: provider
modified: '2026-07-19'
name: Hyde
nav: Providers
network: true
overview: 'Hyde is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Artificial Intelligence, Machine Learning, and Reasoning Models.


  Hyde''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 17.9
      score: 3.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.06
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyde/hyde-2026-07-25T221826.png
security:
- kind: domain-security
  name: Hyde Domain Security
  slug: hyde-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyde
tags:
- Company
- Ai Apps
- Artificial Intelligence
- Machine Learning
- Reasoning Models
- Enterprise AI
- Model Training
- LLM
- Foundation Models
website: https://hyde.ai/
---
