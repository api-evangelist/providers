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
  href: https://artifacts.apis.io/brelyon/security/brelyon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brelyon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brelyon.com/
- group: operate
  title: ''
  type: Support
  url: https://www.brelyon.com/support-2/support/
- group: company
  title: ''
  type: Blog
  url: https://www.brelyon.com/news/
- group: start
  title: ''
  type: SignUp
  url: https://www.brelyon.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://www.brelyon.com/log-in/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brelyon.com/order-page/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brelyon
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC9wRknKRClTLuYaEk-LeMmg
- group: agent
  href: https://artifacts.apis.io/brelyon/llms/brelyon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brelyon-llms.txt
coverage:
  checked: '2026-08-08'
  detail: Brelyon sells headset-free display hardware plus end-user desktop software (Brelyon Suite, Focal Studio, Visual Engine) and publishes no developer surface at all — brelyon.com/api, /docs and /developers all 404, api./docs./developer./mcp.brelyon.com do not resolve, and the only machine-readable endpoint on the domain is the WordPress core + WooCommerce REST index at /wp-json/, which is the marketing CMS rather than a product API.
  evidence:
  - status: 404
    url: https://www.brelyon.com/developers
  - status: 404
    url: https://www.brelyon.com/api
  - status: 404
    url: https://www.brelyon.com/openapi.json
  - status: 404
    url: https://www.brelyon.com/.well-known/agent-card.json
  - status: 200
    url: https://www.brelyon.com/llms.txt
  - status: 200
    url: https://www.brelyon.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-08-08'
description: Brelyon is an MIT Media Lab spin-off building headset-free virtual displays — desktop monitors that use electro-optics and computational rendering to produce monocular image depth rather than autostereoscopic 3D. Its Ultra Reality line delivers a 122-inch virtual screen filling roughly 110 degrees of field of view, alongside Ultra Reality Extend (a multi-focal monitor that renders AI-generated overlays at different depths), Ultra Reality Mini, and experimental Hyper Displays. The company is headquartered in San Mateo, California with an international office in Taichung, Taiwan, and sells into enterprise simulation, training, teleoperation and medical visualization; prosumer flight simulation, gaming, trading and content production; and automotive in-vehicle HMI integration. Brelyon ships desktop software (Brelyon Suite, Focal Studio, Visual Engine, Stream Weaver) for distortion correction, monitor merging and multi-focal content creation, but publishes no public developer program,
  API, or SDK.
image: https://www.brelyon.com/wp-content/themes/brelyon-0430_2026/assets/images/blue-logo.svg
layout: provider
modified: '2026-08-08'
name: Brelyon
nav: Providers
network: true
overview: 'Brelyon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Displays, Hardware, Immersive Technology, and Virtual Reality.


  Brelyon''s developer surface includes support, engineering blog, signup flow, pricing, YouTube channel, and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.71
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brelyon/brelyon-2026-09-02T144946.png
security:
- kind: domain-security
  name: Brelyon Domain Security
  slug: brelyon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brelyon
tags:
- Company
- Displays
- Hardware
- Immersive Technology
- Virtual Reality
- Simulation and Training
- Automotive HMI
- Optics
- Visualization
website: https://www.brelyon.com/
---
