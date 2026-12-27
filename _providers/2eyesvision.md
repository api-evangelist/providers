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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/2eyesvision/security/2eyesvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2eyesvision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.2eyesvision.com/
- group: company
  title: ''
  type: Blog
  url: https://www.2eyesvision.com/2eyes-knowledge-hub/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.2eyesvision.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.2eyesvision.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.2eyesvision.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/2eyesvision/llms/2eyesvision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/2eyesvision-llms.txt
- group: commercial
  href: https://artifacts.apis.io/2eyesvision/plans/2eyesvision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/2eyesvision-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/2eyesvision/privacy/2eyesvision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/2eyesvision-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: 2EyesVision sells SimVis Gekko, a CE/UKCA/FCC-marked binocular visual simulator controlled from a wireless iPad, as a finished clinical instrument - the whole public site, including the provider's own 240-line llms.txt page index, contains zero occurrences of the word "API", there is no developer, docs or api subdomain (all NXDOMAIN), no GitHub organization, and no package on any registry.
  evidence:
  - status: 200
    url: https://www.2eyesvision.com/llms.txt
  - status: 404
    url: https://www.2eyesvision.com/openapi.json
  - status: 404
    url: https://www.2eyesvision.com/.well-known/api-catalog
  - status: 404
    url: https://api.github.com/orgs/2eyesvision
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: '2EyesVision (2Eyes Vision, S.L.) is a Madrid, Spain based ophthalmic and optical technologies company, founded as a spin-off of the Spanish National Research Council (CSIC) out of the Visual Optics and Biophotonics Lab. It designs, manufactures and sells SimVis Gekko, a binocular visual simulator built on tunable liquid-lens temporal multiplexing that lets a patient experience premium presbyopia and cataract corrections - monofocal, EDOF, trifocal, monovision and mix-and-match intraocular lens designs - before implantation or refractive surgery. The device is CE, UKCA and FCC marked, is controlled from a wireless iPad, is cloud-connected for remote app and lens-simulation updates, and is distributed across 18 countries on 4 continents. 2EyesVision publishes no public API, SDK, webhook surface or developer program: the product is an end-user clinical instrument, and the only machine-readable document it serves is an SEO-generated llms.txt.'
image: https://www.2eyesvision.com/wp-content/uploads/2023/02/2EyesVision_-Isotipo-sobre-naranja-evo.jpeg
layout: provider
modified: '2026-09-05'
name: 2Eyes Vision
nav: Providers
network: true
overview: '2Eyes Vision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Ophthalmology, Vision Care, and Optics.


  2Eyes Vision''s developer surface includes engineering blog, support, and 7 more developer resources.'
plans:
- name: 2Eyes Vision Plans Pricing
  plan_count: 0
  slug: 2eyesvision-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/2eyesvision/2eyesvision-2026-10-11T092036.png
security:
- kind: domain-security
  name: 2Eyes Vision Domain Security
  slug: 2eyesvision-domain-security
  summary_line: TLSv1.3
slug: 2eyesvision
tags:
- Company
- Medical Devices
- Ophthalmology
- Vision Care
- Optics
- Health
- Simulation
- Spain
website: https://www.2eyesvision.com/
---
