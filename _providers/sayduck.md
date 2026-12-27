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
api_count: 1
apis:
- description: In-page JavaScript API exposed by the embedded Sayduck 3D viewer/configurator Web Component. Accessed via DOM CustomEvents (sayduck.api-ready) once the viewer loads, with namespaces for variants, conf
  name: Sayduck 3D Viewer API
  slug: sayduck-3d-viewer-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sayduck.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: http://sayduck.com
- group: start
  title: ''
  type: Portal
  url: https://help.sayduck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sayduck.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.sayduck.com/en/article/3d-viewer-api-documentation-1ftbxnx/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sayduck.com/en/article/getting-started-d0bngy/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sayduck.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sayduck.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sayduck.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.sayduck.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sayduck.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sayduck.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sayduck
- group: design
  href: https://artifacts.apis.io/sayduck/components/sayduck-components.yml
  title: ''
  type: Components
  url: components/sayduck-components.yml
- group: design
  href: https://artifacts.apis.io/sayduck/conventions/sayduck-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sayduck-conventions.yml
- group: design
  href: https://artifacts.apis.io/sayduck/lifecycle/sayduck-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sayduck-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Sayduck/sayduck-platform-release/releases
- group: operate
  href: https://artifacts.apis.io/sayduck/changelog/sayduck-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sayduck-changelog.yml
- group: agent
  href: https://artifacts.apis.io/sayduck/llms/sayduck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sayduck-llms.txt
- group: auth
  href: https://artifacts.apis.io/sayduck/security/sayduck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sayduck-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sayduck/terms/sayduck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sayduck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sayduck/privacy/sayduck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sayduck-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/sayduck/data-license/sayduck-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sayduck-data-license.yml
created: '2026-07-17'
description: Sayduck is a 3D product visualization platform for ecommerce that turns static product pages into interactive shopping experiences. Brands upload 3D assets to a self-service platform and embed them as interactive 3D configurators, WebAR (view-in-your-space) experiences, and virtual product photography. The public integration surface is a browser-native Web Component (`<sayduck-viewer>`) with an in-page JavaScript API driven by DOM CustomEvents; the platform is backed by a GraphQL API internally. Founded in 2012 by Niklas Slotte, part of Goodbye Kansas Group 2019-2023, and independent since 2024 via The Optical Foundry.
image: https://static.wixstatic.com/media/f4f00a_7c822c9db9194c5793d6d732ab9250f7~mv2.png
layout: provider
modified: '2026-10-06'
name: SayDuck
nav: Providers
network: true
overview: 'SayDuck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D, Augmented Reality, E-Commerce, and Product Visualization.


  SayDuck''s developer surface includes developer portal, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 16 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 25.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 24.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sayduck/sayduck-2026-09-02T154455.png
security:
- kind: domain-security
  name: SayDuck Domain Security
  slug: sayduck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sayduck
tags:
- Company
- 3D
- Augmented Reality
- E-Commerce
- Product Visualization
- WebAR
- 3D Configurator
- Web Components
website: http://sayduck.com
---
