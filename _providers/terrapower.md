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
  href: https://artifacts.apis.io/terrapower/security/terrapower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terrapower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terrapower.com
- group: other
  title: ''
  type: Natrium
  url: https://www.terrapower.com/natrium/
- group: other
  title: ''
  type: Isotopes
  url: https://www.terrapower.com/isotopes/
- group: other
  title: ''
  type: Wyoming
  url: https://www.terrapower.com/wyoming/
- group: operate
  title: ''
  type: NatriumFAQ
  url: https://www.terrapower.com/natrium-faq/
- group: other
  title: ''
  type: Future
  url: https://www.terrapower.com/future/
- group: company
  title: ''
  type: News
  url: https://www.terrapower.com/news/
- group: other
  title: ''
  type: Suppliers
  url: https://www.terrapower.com/suppliers/
- group: company
  title: ''
  type: Careers
  url: https://www.terrapower.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.terrapower.com/contact/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/terrapower
- group: other
  title: ''
  type: ARMI
  url: https://github.com/terrapower/armi
- group: docs
  title: ''
  type: ARMIDocumentation
  url: https://terrapower.github.io/armi/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/terrapower
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TerraPower
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@TerraPowerLLC
- group: company
  title: ''
  type: Blog
  url: https://www.terrapower.com/news/
created: '2026-05-24'
description: TerraPower is a Bellevue, Washington-based advanced nuclear innovation company founded in 2006 with Bill Gates as founder and chair. Its flagship product is the Natrium reactor, a 345 MWe sodium-cooled fast reactor co-developed with GE Vernova Hitachi Nuclear Energy and paired with an integrated molten salt energy storage system that can boost output to 500 MWe for up to five-plus hours to follow renewable grid load. TerraPower broke ground in 2024 on the first commercial Natrium demonstration plant in Kemmerer, Wyoming under the U.S. Department of Energy's Advanced Reactor Demonstration Program (ARDP), a 50/50 cost-share with up to $2 billion in federal funding. The company's second business line, TerraPower Isotopes (TPI), produces research-grade actinium-225 — an alpha-emitting radionuclide used in targeted alpha therapy for cancer — from DOE thorium-229 stockpiles in partnership with Isotek, with a lab in Everett WA and a cGMP manufacturing facility under construction in
  Philadelphia's Bellwether District. TerraPower has no commercial developer API, SDK, or public partner integration platform; its revenue model is reactor sales, plant operation, and isotope supply contracts with pharmaceutical partners including Aktis Oncology, Advanced Accelerator Applications, Cardinal Health, and Point Biopharma. The company does maintain a meaningful open-source nuclear engineering footprint on GitHub — most notably ARMI (Advanced Reactor Modeling Interface), an Apache 2.0 Python framework for nuclear reactor design and analysis automation used internally to design Natrium and made available to the wider reactor engineering community.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terrapower.png
layout: provider
modified: '2026-05-24'
name: TerraPower
nav: Providers
network: true
overview: 'TerraPower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nuclear, Advanced Nuclear, Reactors, Sodium-Cooled Fast Reactor, and Natrium.


  TerraPower''s developer surface includes product news, GitHub presence, YouTube channel, engineering blog, and 14 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terrapower/terrapower-2026-06-20T195136.png
security:
- kind: domain-security
  name: TerraPower Domain Security
  slug: terrapower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terrapower
tags:
- Nuclear
- Advanced Nuclear
- Reactors
- Sodium-Cooled Fast Reactor
- Natrium
- Small Modular Reactor
- Energy Storage
- Molten Salt
- Clean Energy
- Medical Isotopes
- Actinium-225
- Targeted Alpha Therapy
- Cancer Treatment
- Reactor Design
- Open Source
website: https://www.terrapower.com
---
