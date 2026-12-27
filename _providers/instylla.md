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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/instylla/security/instylla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instylla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instylla.com/
- group: company
  title: ''
  type: About
  url: https://instylla.com/about/
- group: company
  title: ''
  type: Blog
  url: https://instylla.com/press-releases/
- group: company
  title: ''
  type: BlogRSS
  url: https://instylla.com/feed/
- group: operate
  title: ''
  type: ContactUs
  url: https://instylla.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://instylla.com/careers/
- group: other
  title: ''
  type: CaseStudies
  url: https://instylla.com/case-studies/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instylla/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/instylla
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/instylla_stock/
coverage:
  checked: '2026-08-23'
  detail: Instylla is an FDA-PMA medical device manufacturer whose product is an injectable hydrogel embolic agent, not software; its entire web presence is a seven-page WordPress marketing site (Solutions / Clinical Study / Case Studies / About / News / Careers / Contact) whose only login is a clinical "Study Portal" for trial sites, and the full Wayback URL inventory for instylla.com contains no developer, docs or API path ever.
  evidence:
  - status: 202
    url: https://instylla.com/openapi.json
  - status: 202
    url: https://instylla.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/search/repositories?q=instylla
  - status: 404
    url: https://pypi.org/pypi/instylla/json
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Instylla, Inc. is a privately held medical device company headquartered in Bedford, Massachusetts, founded in 2017 by Incept LLC to develop next-generation resorbable liquid embolic agents for interventional radiology, with initial clinical applications in interventional oncology and peripheral hemostasis. Its flagship product, the Embrace Hydrogel Embolic System, received U.S. FDA premarket approval (PMA) in August 2025 for the embolization of hypervascular tumors in peripheral arteries of 5 mm or less, and began commercial use in January 2026; the company also markets the FDA-cleared Tembo Embolic System. Embrace is delivered as two injectable polyethylene-glycol precursors that crosslink in the vessel lumen into a soft hydrogel and then resorb by hydrolysis over roughly eleven months. Instylla is a device manufacturer rather than a software vendor: it publishes no developer program, no public API, and no machine-readable interface contract.'
image: https://instylla.com/wp-content/uploads/2021/08/Instyla-Social-Share-Image-v2.jpg
layout: provider
modified: '2026-08-23'
name: Instylla
nav: Providers
network: true
overview: 'Instylla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Interventional Radiology, and Oncology.


  Instylla''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instylla/instylla-2026-09-02T145904.png
security:
- kind: domain-security
  name: Instylla Domain Security
  slug: instylla-domain-security
  summary_line: TLSv1.3 · DMARC
slug: instylla
tags:
- Company
- Medical Devices
- Healthcare
- Interventional Radiology
- Oncology
- Embolization
- Life Sciences
- Biomaterials
website: https://instylla.com/
---
