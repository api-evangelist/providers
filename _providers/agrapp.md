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
  url: https://agrapp.cl
- group: commercial
  title: ''
  type: Pricing
  url: https://agrapp.cl/planes
- group: start
  title: ''
  type: SignUp
  url: http://unete.agrapp.cl/
- group: start
  title: ''
  type: Login
  url: https://agrapp.cl/users/sign_in
- group: operate
  title: ''
  type: Support
  url: mailto:soporte@agrapp.cl
- group: auth
  href: https://artifacts.apis.io/agrapp/security/agrapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agrapp-domain-security.yml
created: '2026-07-17'
description: Agrapp is a Chilean agricultural technology (AgTech) company offering "el cuaderno de campo inteligente" (the intelligent field notebook) — a mobile and web SaaS platform that helps small and medium farmers record, track, and manage their field operations without complex spreadsheets. Founded in 2016 in Santiago and backed by 500 Global, Start-Up Chile, OpenBeauchef, and ChileGlobal Ventures, the platform provides labor and task tracking with per-task cost analysis, inventory and supply (bodega) control, a work calendar, worker attendance and performance monitoring, WhatsApp and email alerts, and agricultural plus financial reporting to support data-driven decisions. It runs on iOS and Android with an offline mode that syncs when connectivity returns. Agrapp does not currently publish a public developer API, SDK, or developer documentation; this profile captures its public web surface, commercial links, and domain security posture.
image: https://s3-us-west-2.amazonaws.com/agrapp-bucket/uploads/images/ad_opengraph.png
layout: provider
modified: '2026-07-17'
name: Agrapp
nav: Providers
network: true
overview: 'Agrapp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Farm Management, and Software-as-a-Service.


  Agrapp''s developer surface includes pricing, signup flow, support, and 3 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.53
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 5.5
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
screenshot: https://apis.io/screenshots/agrapp/agrapp-2026-07-25T195321.png
security:
- kind: domain-security
  name: Agrapp Domain Security
  slug: agrapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agrapp
tags:
- Company
- Agriculture
- AgTech
- Farm Management
- Software-as-a-Service
- Chile
- Latin America
- Mobile
website: https://agrapp.cl
---
