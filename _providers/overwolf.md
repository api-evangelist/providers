---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Develop lightweight in-game applications using simple HTML and JavaScript, ensuring ease of use and quick deployment.
  name: Overwolf API
  slug: overwolf-api
- baseURL: https://api.curseforge.com
  baseurl_source: declared
  description: The Categories API from Curse — 1 operation(s) for categories. Part of the CurseForge API (api.curseforge.com).
  name: Overwolf Categories API
  slug: overwolf-categories-api
- baseURL: https://api.curseforge.com
  baseurl_source: declared
  description: The Files API from Curse — 7 operation(s) for files. Part of the CurseForge API (api.curseforge.com).
  name: Overwolf Files API
  slug: overwolf-files-api
- baseURL: https://api.curseforge.com
  baseurl_source: declared
  description: The Games API from Curse — 6 operation(s) for games. Part of the CurseForge API (api.curseforge.com).
  name: Overwolf Games API
  slug: overwolf-games-api
- baseURL: https://api.curseforge.com
  baseurl_source: declared
  description: The Minecraft API from Curse — 4 operation(s) for minecraft. Part of the CurseForge API (api.curseforge.com).
  name: Overwolf Minecraft API
  slug: overwolf-minecraft-api
- baseURL: https://api.curseforge.com
  baseurl_source: declared
  description: The Mods API from Curse — 19 operation(s) for mods. Part of the CurseForge API (api.curseforge.com).
  name: Overwolf Mods API
  slug: overwolf-mods-api
- baseURL: https://api.curseforge.com
  baseurl_source: declared
  description: The Subscriptions API from Curse — 5 operation(s) for subscriptions. Part of the CurseForge API (api.curseforge.com).
  name: Overwolf Subscriptions API
  slug: overwolf-subscriptions-api
- baseURL: https://api.curseforge.com
  baseurl_source: declared
  description: The UserMods API from Curse — 2 operation(s) for usermods. Part of the CurseForge API (api.curseforge.com).
  name: Overwolf User Mods API
  slug: overwolf-usermods-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/overwolf/plans/overwolf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overwolf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/overwolf/rate-limits/overwolf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/overwolf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/overwolf/finops/overwolf-finops.yml
  title: ''
  type: FinOps
  url: finops/overwolf-finops.yml
- group: auth
  href: https://artifacts.apis.io/overwolf/security/overwolf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overwolf-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/overwolf
- group: start
  title: ''
  type: Portal
  url: https://dev.overwolf.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.overwolf.com/
- group: start
  title: ''
  type: Signup
  url: https://www.overwolf.com/creators/#download-odk
- group: company
  title: ''
  type: Website
  url: https://www.overwolf.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/overwolf
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/overwolf
- group: operate
  title: ''
  type: Support
  url: https://support.overwolf.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.overwolf.com/legal/developers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.overwolf.com/legal/privacy/
- group: other
  href: https://artifacts.apis.io/overwolf/privacy/overwolf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/overwolf-privacy-policy.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.curseforge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.curseforge.com/rest-api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.curseforge.com/rest-api/
- group: company
  title: ''
  type: Blog
  url: https://blog.curseforge.com/
created: '2025-02-08'
description: Overwolf enables developers to build lightweight in-game applications and overlays using HTML and JavaScript. The platform provides APIs for game events, game data, and in-game overlay functionality.
finops:
- has_sources: false
  method: generated
  name: Overwolf Finops
  primary_unit: request
  service_category: API
  slug: overwolf-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/overwolf.png
layout: provider
modified: '2026-04-28'
name: Overwolf
nav: Providers
network: true
overview: 'Overwolf is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Categories API, Files API, Games API, and 5 more. Tagged areas include Gaming, In-Game Apps, Overlays, Mods, and Minecraft.


  Overwolf''s developer surface includes developer portal, documentation, signup flow, engineering blog, support, API reference, and 13 more developer resources.'
plans:
- name: Overwolf Plans Pricing
  plan_count: 3
  slug: overwolf-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Overwolf Rate Limits
  slug: overwolf-rate-limits
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 58.2
    developer_ergonomics: 39.5
    discoverability: 53.6
    operational_transparency: 11.9
  previous_composite: 33.2
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/overwolf/overwolf-2026-06-20T191241.png
security:
- kind: domain-security
  name: Overwolf Domain Security
  slug: overwolf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: overwolf
tags:
- Gaming
- In-Game Apps
- Overlays
- Mods
- Minecraft
- Game Content
- Developer Platform
- Catalog
website: https://www.overwolf.com/
---
