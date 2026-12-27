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
- group: other
  href: https://artifacts.apis.io/viraj-aero/hosts/viraj-aero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viraj-aero-hosts.yml
- group: other
  href: https://artifacts.apis.io/viraj-aero/vendors/viraj-aero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/viraj-aero-vendors.yml
- group: auth
  href: https://artifacts.apis.io/viraj-aero/security/viraj-aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viraj-aero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.viraj-aero.com/
- group: company
  title: ''
  type: Blog
  url: https://www.viraj-aero.com/news-insights
- group: operate
  title: ''
  type: Support
  url: https://www.viraj-aero.com/contact/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viraj-aero.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.viraj-aero.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.viraj-aero.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viraj-aero/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@VirajAero
- group: other
  title: ''
  type: X
  url: https://x.com/VirajAero
coverage:
  checked: '2026-12-24'
  detail: Viraj Aero sells steam-injected turbine hardware (EYJA aircraft engine, GENA on-site power); its site has no developer, docs or API section, llms.txt and sitemap.xml 404, api.viraj-aero.com does not resolve, and its GitHub org VIRAJ-AERO has no public repositories.
  evidence:
  - status: 200
    url: https://www.viraj-aero.com/
  - status: 404
    url: https://www.viraj-aero.com/llms.txt
  - status: 404
    url: https://www.viraj-aero.com/sitemap.xml
  - status: 200
    url: https://github.com/VIRAJ-AERO
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Viraj Aero is a Y Combinator-backed aerospace and energy company developing steam-injected gas turbines with a proprietary closed-loop water-recovery system that captures water from the exhaust, aiming for higher efficiency, lower fuel use and CO2, and reduced NOx. Its products are EYJA, a light-aviation turbine engine, GENA, a compact aircraft-engine-based on-site power system for data centers and industry, and a water-recovery condenser for genset upgrades. It sells hardware and does not publish a public API or developer program.
image: https://cdn.prod.website-files.com/6ab05dbcdadf5ab3c03333ed/6ab6c1a8fcd361dc27e521e0_VIRAJ_TERRAIN-29.jpg
layout: provider
modified: '2026-12-24'
name: Viraj Aero
nav: Providers
network: true
overview: 'Viraj Aero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Aircraft Engines, Energy, and Power Generation.


  Viraj Aero''s developer surface includes engineering blog, support, YouTube channel, and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viraj Aero Domain Security
  slug: viraj-aero-domain-security
  summary_line: TLSv1.3 · HSTS
slug: viraj-aero
tags:
- Company
- Aerospace
- Aircraft Engines
- Energy
- Power Generation
- Hardware
website: https://www.viraj-aero.com/
---
