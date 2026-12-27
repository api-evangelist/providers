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
  href: https://artifacts.apis.io/zibra-ai/security/zibra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zibra-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zibra.ai
- group: docs
  title: ''
  type: Documentation
  url: https://zibra.notion.site/ZibraVDB-Documentation-4cb92e96487f4f31893469eb407ba097
- group: company
  title: ''
  type: Blog
  url: https://zibra.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zibra.ai/#pricing
- group: operate
  title: ''
  type: Support
  url: https://zibra.ai/get-help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zibra.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zibra.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZibraAI
- group: build
  href: https://artifacts.apis.io/zibra-ai/packages/zibra-ai-packages.yml
  title: ''
  type: Packages
  url: packages/zibra-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/zibra-ai/packages/zibra-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/zibra-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/zibra-ai/llms/zibra-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zibra-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/zibra-ai/terms/zibra-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zibra-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zibra-ai/privacy/zibra-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zibra-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zibra-ai/eligibility/zibra-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zibra-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zibra-ai/ai-preferences/zibra-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zibra-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zibra-ai/data-license/zibra-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zibra-ai-data-license.yml
created: '2026-07-17'
description: Zibra AI is a Ukrainian deep-tech company building AI-powered real-time volumetric rendering and compression technology for VFX, gaming, virtual production, film, and TV. Its flagship product, ZibraVDB, compresses OpenVDB volumetric datasets to roughly five percent of their original size while preserving visual quality, enabling real-time playback of smoke, fire, fog, and other volumetric effects. Zibra ships a native C++ ZibraVDB SDK (DirectX 12, Vulkan, and Metal on Windows, Linux, and macOS) alongside plugins for Unreal Engine, Houdini, and Unity, with Blender support in progress. It exposes no public REST/HTTP API; integration is through the SDK and digital-content-creation plugins. Surfaced as an a16z portfolio company and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zibra-ai.png
layout: provider
modified: '2026-07-21'
name: Zibra AI
nav: Providers
network: true
overview: 'Zibra AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Volumetric, VFX, 3D Graphics, and Game Development.


  Zibra AI''s developer surface includes documentation, engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zibra-ai/zibra-ai-2026-09-02T171728.png
security:
- kind: domain-security
  name: Zibra AI Domain Security
  slug: zibra-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zibra-ai
tags:
- Company
- Volumetric
- VFX
- 3D Graphics
- Game Development
- Real-Time Rendering
- Compression
- SDK
- OpenVDB
- Unreal Engine
- Houdini
website: https://zibra.ai
---
