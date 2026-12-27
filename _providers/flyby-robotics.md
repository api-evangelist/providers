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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.flybyrobotics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flybydev.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flybydev.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flybydev.com/quickstart/getting-started
- group: build
  title: ''
  type: SDKs
  url: https://github.com/flybydev/flyby-sdk-release
- group: build
  href: https://artifacts.apis.io/flyby-robotics/packages/flyby-robotics-packages.yml
  title: ''
  type: Packages
  url: packages/flyby-robotics-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flybydev
- group: operate
  href: https://artifacts.apis.io/flyby-robotics/changelog/flyby-robotics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flyby-robotics-changelog.yml
- group: agent
  href: https://artifacts.apis.io/flyby-robotics/llms/flyby-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyby-robotics-llms.txt
- group: auth
  href: https://artifacts.apis.io/flyby-robotics/security/flyby-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyby-robotics-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flybyrobotics.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flybyrobotics.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/flyby-robotics/terms/flyby-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flyby-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flyby-robotics/privacy/flyby-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flyby-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flyby-robotics/eligibility/flyby-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flyby-robotics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flyby-robotics/ai-preferences/flyby-robotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flyby-robotics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flyby-robotics/data-license/flyby-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flyby-robotics-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flybydev/modulus
created: '2026-07-17'
description: 'Flyby Robotics is an American manufacturer of open-architecture, NDAA-compliant medium-lift drones built as a platform for physical and edge AI. Its F-11 series (F-11T, F-11S, F-11H) pairs onboard NVIDIA Jetson Orin NX GPU compute (up to 314 TOPS) and an open ArduPilot/CubePilot flight controller with a developer-facing C++ SDK, so engineers can register custom payloads, stream video over GStreamer, and programmatically control the aircraft. The company ships the Flyby SDK (flyby-sdk-release) through GitHub and documents it at docs.flybydev.com, targeting ISR, photogrammetry, public-safety, research, and drone-delivery use cases. Flyby Robotics raised a $4M pre-seed backed by investors including MaC Venture Capital, Gaingels, and Anthemis Group. This profile captures Flyby''s developer surface as it exists today: an on-board SDK and docs rather than a hosted REST API.'
image: https://www.flybyrobotics.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Flyby Robotics
nav: Providers
network: true
overview: 'Flyby Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Robotics, Physical AI, and Edge AI.


  Flyby Robotics'' developer surface includes documentation, getting-started guide, changelog, and 15 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 22.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flyby-robotics/flyby-robotics-2026-07-25T214852.png
security:
- kind: domain-security
  name: Flyby Robotics Domain Security
  slug: flyby-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyby-robotics
tags:
- Company
- Drones
- Robotics
- Physical AI
- Edge AI
- SDK
- Aerial Systems
- Hardware
- Drone Delivery
website: https://www.flybyrobotics.com/
---
