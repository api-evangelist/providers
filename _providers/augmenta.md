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
  href: https://artifacts.apis.io/augmenta/security/augmenta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augmenta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.augmenta.ai
- group: other
  title: ''
  type: Product
  url: https://www.augmenta.ai/electrical
- group: other
  title: ''
  type: Approach
  url: https://www.augmenta.ai/our-approach
- group: other
  title: ''
  type: Thesis
  url: https://www.augmenta.ai/thesis
- group: docs
  title: ''
  type: Documentation
  url: https://docs.augmenta.ai
- group: other
  title: ''
  type: Resources
  url: https://www.augmenta.ai/resources
- group: company
  title: ''
  type: Careers
  url: https://www.augmenta.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.augmenta.ai/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/augmenta-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/augmenta-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/AugmentaAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AugmentaAI
- group: other
  title: ''
  type: Email
  url: mailto:info@augmenta.ai
- group: other
  title: ''
  type: Sales
  url: mailto:sales@augmenta.ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@augmenta.ai
created: '2026-05-25'
description: Augmenta is a Toronto-based generative AI company building the Augmenta Construction Platform (ACP), a Spatial AI system that automates building design — starting with electrical raceway routing and expanding into mechanical and plumbing (MEP). ACP ingests Revit models, accepts conduit run schedules, fly/no-fly zones, and project specifications, then generates clash-free, constructable 3D conduit routes in the cloud and exports them back into Revit as system conduit ready for detailing and prefabrication. The platform combines computational geometry, advanced optimization, and machine learning to handle data-center, hospital, and school-scale electrical builds, and is marketed to VDC teams and electrical contractors as a way to cut BIM time by roughly two-thirds. Augmenta was founded by veterans of generative design for advanced manufacturing, won EC&M 2026 Product of the Year, was named to the 2026 Global Cleantech 100, and signed a five-year strategic partnership with E-J
  Electric Installation Co. The product is delivered as a SOC2-certified Revit add-in with a cloud back-end; there is no public REST API, SDK, or open-source release.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/augmenta.png
layout: provider
modified: '2026-05-25'
name: Augmenta
nav: Providers
network: true
overview: 'Augmenta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, AEC, MEP, Electrical Design, and Building Design.


  Augmenta''s developer surface includes documentation, GitHub presence, YouTube channel, support, and 12 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 17.9
      score: 3.1
      weight: 0.15
    base: 8.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/augmenta/augmenta-2026-06-20T172556.png
security:
- kind: domain-security
  name: Augmenta Domain Security
  slug: augmenta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: augmenta
tags:
- Construction
- AEC
- MEP
- Electrical Design
- Building Design
- BIM
- Revit
- Spatial AI
- Generative AI
- Foundation Models
- Generative Design
- Computational Geometry
- Optimization
- Data Center
- Prefabrication
website: https://www.augmenta.ai
---
