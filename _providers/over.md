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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Overworldai/world_engine/issues
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/Overworldai/world_engine/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/over/security/over-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/over-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://over.world/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Overworldai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Overworldai/world_engine
- group: docs
  title: ''
  type: Documentation
  url: https://overworld-world-engine.readthedocs-hosted.com/en/latest/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://overworld-world-engine.readthedocs-hosted.com/en/latest/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://over.world/install
- group: company
  title: ''
  type: Blog
  url: https://over.world/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://over.world/privacy
- group: build
  href: https://artifacts.apis.io/over/packages/over-packages.yml
  title: ''
  type: Packages
  url: packages/over-packages.yml
- group: build
  href: https://artifacts.apis.io/over/packages/over-packages.yml
  title: ''
  type: SDKs
  url: packages/over-packages.yml
- group: agent
  href: https://artifacts.apis.io/over/llms/over-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/over-llms.txt
- group: other
  href: https://artifacts.apis.io/over/privacy/over-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/over-privacy-policy.yml
created: '2026-07-17'
description: Overworld is an open-science AI research lab building interactive world models - AI-generated video environments that respond in real time to text prompts and controller input at game-level framerates. Its open-source World Engine is a Python inference library that loads Waypoint world models and LoRA adapters from HuggingFace to generate playable, promptable worlds locally or in the browser. Founded by Louis Castricato (CEO) and Shahbuland Matiana (Head of Mathematical Research), both formerly of CarperAI and Stability AI, the team operates openly and publishes its infrastructure as public open-source repositories. Overworld does not currently expose a hosted REST API; its primary developer artifact is the first-party world_engine Python SDK.
image: https://over.world/favicon/icon1.png
layout: provider
modified: '2026-07-20'
name: Over
nav: Providers
network: true
overview: 'Over is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, World Models, Generative AI, and Video Generation.


  Over''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    - against: base
      contribution: -1.29
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/over/over-2026-08-07T191122.png
security:
- kind: domain-security
  name: Over Domain Security
  slug: over-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: over
tags:
- Company
- Artificial Intelligence
- World Models
- Generative AI
- Video Generation
- Gaming
- Machine Learning
- SDK
- Python
website: https://over.world/
---
