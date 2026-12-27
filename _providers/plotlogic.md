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
  href: https://artifacts.apis.io/plotlogic/security/plotlogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plotlogic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plotlogic.com
- group: company
  title: ''
  type: Blog
  url: https://plotlogic.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://plotlogic.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plotlogic.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://platform.plotlogic.com/
- group: other
  href: https://artifacts.apis.io/plotlogic/privacy/plotlogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plotlogic-privacy-policy.yml
created: '2026-07-17'
description: Plotlogic is a mining technology company that builds AI-driven sensing systems for real-time ore and material characterisation. Its flagship product, OreSense, scans rock in open-pit, stockpile, and underground mining operations and delivers decision-ready quantitative mineralogy in under 15 minutes, compared with more than an hour for traditional laboratory assay methods. The hardware is engineered for harsh mining environments and integrates into existing operational workflows so mines can reduce waste, improve grade control, and make faster material-routing decisions. Plotlogic is headquartered in Zillmere, Queensland, Australia, and is backed by the deep-tech venture firm DCVC. Customer access is delivered through an enterprise client platform rather than a public developer API; there is no published developer program, SDK, or API documentation at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plotlogic.png
layout: provider
modified: '2026-07-20'
name: Plotlogic
nav: Providers
network: true
overview: 'Plotlogic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Artificial Intelligence, Sensors, and Material Characterisation.


  Plotlogic''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plotlogic/plotlogic-2026-09-02T151532.png
security:
- kind: domain-security
  name: Plotlogic Domain Security
  slug: plotlogic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plotlogic
tags:
- Company
- Mining
- Artificial Intelligence
- Sensors
- Material Characterisation
- Geoscience
- Industrial
- Machine Learning
website: https://plotlogic.com
---
