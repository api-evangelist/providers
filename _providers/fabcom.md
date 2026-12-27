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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.fab.com/o/news
- group: auth
  href: https://artifacts.apis.io/fabcom/security/fabcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.epicgames.com/documentation/en-us/fab/fab-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.epicgames.com/documentation/fab/publisher-get-started-in-fab
- group: operate
  title: ''
  type: Support
  url: https://support.fab.com/s/?ProductOrigin=FabSupport
- group: auth
  href: https://artifacts.apis.io/fabcom/well-known/fabcom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fabcom-security.txt
- group: agent
  href: https://artifacts.apis.io/fabcom/well-known/fabcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fabcom-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fabcom/security/fabcom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fabcom-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/epicgames
- group: design
  href: https://artifacts.apis.io/fabcom/lifecycle/fabcom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fabcom-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.epicgames.com
- group: agent
  href: https://artifacts.apis.io/fabcom/llms/fabcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fabcom-llms.txt
created: '2026-07-17'
description: Fab.com is a digital content marketplace operated by Epic Games, where creators buy and sell 3D models, materials, environments, VFX, audio, and game-ready assets. Launched in October 2024, Fab consolidated four of Epic's prior storefronts — the Unreal Engine Marketplace, the Sketchfab Store, Quixel, and the ArtStation Marketplace — into a single catalog with unified licensing, and integrates into Unreal Engine, UEFN, and the Epic Games Launcher. The fabcom entry was originally added to the API Evangelist network as an a16z portfolio lead for the earlier, unrelated Fab.com flash-sale design-commerce company (2011–2015), which wound down before the domain passed to Epic Games; see x-identity-note. Fab publishes no public developer API, developer portal, or machine-readable specification as of this pass — the surface captured here is its documentation, support, and security-disclosure posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fabcom.png
layout: provider
modified: '2026-10-06'
name: Fab.com
nav: Providers
network: true
overview: 'Fab.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Digital Assets, 3D Content, and Game Development.


  Fab.com''s developer surface includes engineering blog, documentation, getting-started guide, support, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fabcom/fabcom-2026-07-25T214107.png
security:
- kind: domain-security
  name: Fab.com Domain Security
  slug: fabcom-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Fab.com Vulnerability Disclosure
  slug: fabcom-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: fabcom
tags:
- Company
- Marketplace
- Digital Assets
- 3D Content
- Game Development
- Creator Economy
- E-Commerce
- Unreal Engine
- Epic Games
website: https://www.fab.com/
---
