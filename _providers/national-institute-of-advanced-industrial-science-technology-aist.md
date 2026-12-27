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
  href: https://artifacts.apis.io/national-institute-of-advanced-industrial-science-technology-aist/hosts/national-institute-of-advanced-industrial-science-technology-aist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/national-institute-of-advanced-industrial-science-technology-aist-hosts.yml
- group: other
  href: https://artifacts.apis.io/national-institute-of-advanced-industrial-science-technology-aist/vendors/national-institute-of-advanced-industrial-science-technology-aist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/national-institute-of-advanced-industrial-science-technology-aist-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.aist.go.jp/aist_e/news/l_news_index.html
- group: auth
  href: https://artifacts.apis.io/national-institute-of-advanced-industrial-science-technology-aist/security/national-institute-of-advanced-industrial-science-technology-aist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-institute-of-advanced-industrial-science-technology-aist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.aist.go.jp/index_en.html
coverage:
  checked: '2026-10-29'
  detail: No public API documentation or machine-readable contract was found on the provider's website or known API hosts.
  evidence:
  - status: 404
    url: https://www.aist.go.jp/openapi.json
  - status: 404
    url: https://www.aist.go.jp/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: The National Institute of Advanced Industrial Science & Technology (AIST) is one of Japan's largest public research organizations. It focuses on creating and commercializing technologies useful to Japanese industry and society, bridging the gap between innovative seeds and practical applications. Organized into five departments and two centers, AIST employs about 2,300 researchers across twelve research bases nationwide. It actively builds a global network through memorandums of understanding with major research institutes worldwide, and pursues initiatives for a sustainable society across seven research domains.
image: https://www.aist.go.jp/Portals/0/Skins/AIS_en/images/logo.gif
layout: provider
modified: '2026-10-29'
name: National Institute of Advanced Industrial Science & Technology (AIST)
nav: Providers
network: true
overview: National Institute of Advanced Industrial Science & Technology (AIST) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Research, Technology, Japan, Public, and institute.
random_paper: 19
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 8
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 2.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-institute-of-advanced-industrial-science-technology-aist/national-institute-of-advanced-industrial-science-technology-aist-2026-11-03T140005.png
security:
- kind: domain-security
  name: National Institute of Advanced Industrial Science & Technology (AIST) Domain Security
  slug: national-institute-of-advanced-industrial-science-technology-aist-domain-security
  summary_line: TLSv1.3
slug: national-institute-of-advanced-industrial-science-technology-aist
tags:
- Research
- Technology
- Japan
- Public
- institute
- Innovation
website: http://www.aist.go.jp/index_en.html
---
