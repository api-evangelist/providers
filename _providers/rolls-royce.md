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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/rolls-royce/security/rolls-royce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rolls-royce-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rolls-royce.com/media/press-releases.aspx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rolls-royce
- group: company
  title: ''
  type: Website
  url: https://www.rolls-royce.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/rolls-royce
- group: start
  title: ''
  type: SupplierPortal
  url: https://suppliers.rolls-royce.com/
- group: other
  title: ''
  type: TechnologyLicensing
  url: https://www.rolls-royce.com/contact-us/inventors-and-technology-licensing.aspx
- group: design
  href: https://artifacts.apis.io/rolls-royce/vocabulary/rolls-royce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rolls-royce-vocabulary.yml
- group: other
  title: ''
  type: ProductPage
  url: https://github.com/rolls-royce/qc-cfd
created: '2026-05-05'
description: Rolls-Royce plc is a British multinational aerospace and defense company manufacturing aero engines (Trent series), defense propulsion, and power systems. Rolls-Royce does not publish a public developer API. The company operates supplier portals at suppliers.rolls-royce.com and maintains a small GitHub presence with the qc-cfd open-source repository covering quantum computing for computational fluid dynamics research.
features:
- description: Trent family of large turbofan engines for wide-body aircraft
  name: Civil Aerospace Engines
- description: Military aero engines and naval nuclear propulsion
  name: Defence Propulsion
- description: MTU-branded high-speed engines and power generation systems
  name: Power Systems
- description: qc-cfd explores quantum approaches to CFD
  name: Research Open Source
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rolls-royce.png
layout: provider
modified: '2026-07-25'
name: Rolls-Royce
nav: Providers
network: true
overview: 'Rolls-Royce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Defense, Aviation, and Power Systems.


  Rolls-Royce''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 13.2
      score: 6.7
      weight: 0.15
    base: 6.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.67
  coverage:
    artifact_dirs: 6
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rolls-royce/rolls-royce-2026-06-20T193209.png
security:
- kind: domain-security
  name: Rolls-Royce Domain Security
  slug: rolls-royce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rolls-royce
tags:
- Aerospace
- Defense
- Aviation
- Power Systems
website: https://www.rolls-royce.com/
---
