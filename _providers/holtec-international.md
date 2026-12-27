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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/holtec-international/well-known/holtec-international-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holtec-international-well-known.yml
- group: other
  href: https://artifacts.apis.io/holtec-international/hosts/holtec-international-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/holtec-international-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://holtecinternational.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/holtec-international/security/holtec-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holtec-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://holtecinternational.com/
- group: company
  title: ''
  type: AboutUs
  url: https://holtecinternational.com/company/
- group: other
  title: ''
  type: Mission
  url: https://holtecinternational.com/company/mission/
- group: other
  title: ''
  type: Leadership
  url: https://holtecinternational.com/company/leadership/corporate-leadership/
- group: other
  title: ''
  type: Governance
  url: https://holtecinternational.com/company/corporate-governance/
- group: other
  title: ''
  type: QualityAssurance
  url: https://holtecinternational.com/company/quality-assurance/
- group: other
  title: ''
  type: Products
  url: https://holtecinternational.com/products-and-services/
- group: other
  title: ''
  type: SMR
  url: https://holtecinternational.com/products-and-services/smr/
- group: other
  title: ''
  type: Palisades
  url: https://holtecinternational.com/palisades/
- group: company
  title: ''
  type: News
  url: https://holtecinternational.com/news/
- group: operate
  title: ''
  type: PressReleases
  url: https://holtecinternational.com/news/
- group: company
  title: ''
  type: Careers
  url: https://holtec.jobs.hr.cloud.sap/
- group: operate
  title: ''
  type: Contact
  url: https://holtecinternational.com/contact-us/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/holtec-international
- group: company
  title: ''
  type: Blog
  url: https://holtecinternational.com/feed/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://holtecinternational.com/
  reason: no-developer-program
  state: none
created: '2026-05-23'
description: Holtec International is a privately held American supplier of equipment and systems for the nuclear, solar, geothermal, and fossil power-generation industries. The company is best known for its spent-fuel storage and transport casks (HI-STAR, HI-STORM, HI-STORE CISF), decommissioning services through Holtec Decommissioning International (HDI), and its in-development SMR-300 small modular reactor — a roughly 320 MWe two-loop pressurized water reactor with an 80-year design life. Holtec is currently pursuing the first-ever restart of a permanently shut-down U.S. commercial nuclear power plant at Palisades in Michigan, which is also designated as the first deployment site for the SMR-300. The company runs manufacturing facilities in Camden, NJ, Pittsburgh, PA, and Orrville, OH, and partners with Hyundai Engineering & Construction (HDEC) on SMR-300 detailed design and full-scope plant construction.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/holtec-international.png
layout: provider
modified: '2026-05-23'
name: Holtec International
nav: Providers
network: true
overview: 'Holtec International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clean Energy, Decommissioning, Energy, Nuclear, and Nuclear Fuel.


  Holtec International''s developer surface includes product news, engineering blog, and 17 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 13.2
      score: 9.7
      weight: 0.15
    base: 7.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.9
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/holtec-international/holtec-international-2026-06-20T182815.png
security:
- kind: domain-security
  name: Holtec International Domain Security
  slug: holtec-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: holtec-international
tags:
- Clean Energy
- Decommissioning
- Energy
- Nuclear
- Nuclear Fuel
- Palisades
- Reactors
- SMR-300
- Small Modular Reactor
- Spent Fuel Storage
website: https://holtecinternational.com/
---
