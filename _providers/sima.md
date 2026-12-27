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
  url: https://sima.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sima.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sima.ai/
- group: company
  title: ''
  type: Blog
  url: https://sima.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://community.sima.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sima.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SiMa-ai
- group: auth
  href: https://artifacts.apis.io/sima/security/sima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sima-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sima/well-known/sima-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sima-well-known.yml
- group: other
  href: https://artifacts.apis.io/sima/privacy/sima-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sima-privacy-policy.yml
created: '2026-07-17'
description: SiMa.ai is a Silicon Valley machine-learning semiconductor company building a co-optimized hardware and software platform for physical AI at the edge. Its MLSoC (Machine Learning System-on-Chip) family — including the Modalix line delivering roughly 50 TOPS under 10 watts in multiple form factors — targets drones, robotics, automotive, industrial, retail, government, and healthcare. The developer experience centers on the Palette software suite and an agentic development environment that compiles and deploys computer-vision and multimodal models onto SiMa silicon, backed by a Developer Center, a model browser, a Hugging Face model hub (simaai), and a community forum. SiMa.ai ships downloadable SDK/CLI tooling and evaluation hardware (Modalix DevKit) rather than a hosted public HTTP API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sima.png
layout: provider
modified: '2026-07-21'
name: SiMa
nav: Providers
network: true
overview: 'SiMa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Edge AI, Machine Learning, and Semiconductors.


  SiMa''s developer surface includes documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sima/sima-2026-09-02T155519.png
security:
- kind: domain-security
  name: SiMa Domain Security
  slug: sima-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sima
tags:
- Company
- Artificial Intelligence
- Edge AI
- Machine Learning
- Semiconductors
- Computer Vision
- Robotics
- MLSoC
website: https://sima.ai
---
