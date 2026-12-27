---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted generation API that turns a prompt and optional reference images or video into physically accurate, simulation-ready 3D assets (USD / Isaac Sim / MuJoCo). Jobs are submitted to POST /api/jobs/ '
  name: MoonLake AI Generation API
  slug: moonlake-ai-generation-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/moonlake-ai/security/moonlake-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonlake-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moonlakeai.com/
- group: company
  title: ''
  type: Blog
  url: https://moonlakeai.com/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moonlakeai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moonlakeai.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MoonlakeAI
- group: company
  title: ''
  type: Twitter
  url: https://x.com/moonlake
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moonlake-ai
- group: auth
  href: https://artifacts.apis.io/moonlake-ai/authentication/moonlake-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moonlake-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/moonlake-ai/llms/moonlake-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonlake-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/moonlake-ai/terms/moonlake-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moonlake-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moonlake-ai/privacy/moonlake-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moonlake-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moonlake-ai/eligibility/moonlake-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moonlake-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moonlake-ai/ai-preferences/moonlake-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moonlake-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moonlake-ai/data-license/moonlake-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moonlake-ai-data-license.yml
created: '2026-07-17'
description: Moonlake AI Inc. is a San Francisco based company building world models and simulation infrastructure for embodied AI. Its platform turns an image, video, or text description into physically accurate, simulation-ready 3D models of the world — assets shipped with baked-in physics and articulation (joints, ranges, drive limits) that export directly to USD, NVIDIA Isaac Sim, and MuJoCo. Teams generate sim environments and digital twins in hours instead of weeks via a hosted generation API. Moonlake is backed by Threshold (formerly DFJ), AIX Ventures, and NVIDIA's venture arm, and was named to the CB Insights AI 100 in 2026.
image: https://moonlakeai.com/brand/wordmark-dark.svg
layout: provider
modified: '2026-07-20'
name: MoonLake AI
nav: Providers
network: true
overview: 'MoonLake AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, World Models, Simulation, and Embodied AI.


  MoonLake AI''s developer surface includes engineering blog, authentication, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moonlake-ai/moonlake-ai-2026-08-07T184253.png
security:
- kind: authentication
  name: MoonLake AI Authentication
  slug: moonlake-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MoonLake AI Domain Security
  slug: moonlake-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moonlake-ai
tags:
- Company
- Artificial Intelligence
- World Models
- Simulation
- Embodied AI
- Robotics
- 3D Generation
- Digital Twin
- Synthetic Data
website: https://moonlakeai.com/
---
