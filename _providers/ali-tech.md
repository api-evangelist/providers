---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://xaim.io'', ''status'': 302, ''note'': ''declared website redirects to https://apim-core-ai-eastus2-dev.developer.azure-api.net/ — a different registrable domain (xaim.io -> azure-api.net), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/ali-tech/security/ali-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ali-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xaim.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apim-core-ai-eastus2-dev.developer.azure-api.net/
- group: docs
  title: ''
  type: Documentation
  url: https://apim-core-ai-eastus2-dev.developer.azure-api.net/apis
- group: docs
  title: ''
  type: APIReference
  url: https://apim-core-ai-eastus2-dev.developer.azure-api.net/apis
- group: start
  title: ''
  type: SignUp
  url: https://apim-core-ai-eastus2-dev.developer.azure-api.net/signup
created: '2026-07-17'
description: Ali Tech (operating as Xaim) is an AI infrastructure platform that gives startups and AI-driven businesses affordable, predictable compute for running AI workloads. Instead of token-based pricing, Xaim sells reserved processing capacity so teams can reduce processing costs without modifying their existing AI models. The platform is delivered as APIs through an Azure API Management developer portal, and advertises three products - a Compute API for running existing AI models cost effectively, an Insights API for real-time performance-optimization signals, and an Automation API for automating and scaling AI processes. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ali-tech.png
layout: provider
modified: '2026-07-17'
name: Ali Tech
nav: Providers
network: true
overview: 'Ali Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Infrastructure, Compute, and Machine Learning.


  Ali Tech''s developer surface includes documentation, API reference, signup flow, and 3 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 12.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ali-tech/ali-tech-2026-07-25T195606.png
security:
- kind: domain-security
  name: Ali Tech Domain Security
  slug: ali-tech-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ali-tech
tags:
- Company
- Artificial Intelligence
- AI Infrastructure
- Compute
- Machine Learning
- Cost Optimization
website: https://xaim.io
---
