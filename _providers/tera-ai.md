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
  url: https://www.tera-ai.com
- group: company
  title: ''
  type: Blog
  url: https://www.tera-ai.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tera-ai.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tera-ai
- group: agent
  href: https://artifacts.apis.io/tera-ai/llms/tera-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tera-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/tera-ai/security/tera-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tera-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tera-ai/privacy/tera-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tera-ai-privacy-policy.yml
created: '2026-07-17'
description: Tera AI is a San Francisco-based robotics AI company (founded 2023, out of stealth March 2025 with $7.8M seed co-led by Felicis and Inovia) that builds the first unified, software-only spatial reasoning stack for camera-based mapping and navigation across air, onroad, offroad, and sea platforms. Its foundation-model approach delivers GPS-denied, manufacturer-interoperable autonomy that runs on a robot's existing camera and onboard GPU. Tera publishes research (TARDIS/STRIDE) and technical field results but does not currently expose a public developer API, SDK, or documentation portal; this profile captures its public web, research, and GitHub surface.
image: https://cdn.prod.website-files.com/67d165dc37ecc19b7a61d267/6a2665575f385abfe6047cc0_tera-open-graph-image.webp
layout: provider
modified: '2026-07-21'
name: Tera-ai
nav: Providers
network: true
overview: 'Tera-ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Autonomous Navigation, and Spatial AI.


  Tera-ai''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 17.9
      score: 6.6
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tera-ai/tera-ai-2026-09-02T163119.png
security:
- kind: domain-security
  name: Tera-ai Domain Security
  slug: tera-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tera-ai
tags:
- Company
- Robotics
- Artificial Intelligence
- Autonomous Navigation
- Spatial AI
- Computer Vision
- Foundation Models
- Autonomy
website: https://www.tera-ai.com
---
