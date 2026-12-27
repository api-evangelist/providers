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
  href: https://artifacts.apis.io/aeol/security/aeol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeol-domain-security.yml
- group: build
  href: https://artifacts.apis.io/aeol/packages/aeol-packages.yml
  title: ''
  type: Packages
  url: packages/aeol-packages.yml
- group: design
  href: https://artifacts.apis.io/aeol/conformance/aeol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aeol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aeol/llms/aeol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeol-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.aeolkorea.co.kr/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/aeol
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/aeol/
coverage:
  checked: '2026-09-10'
  detail: AEOL KOREA is a Seongnam hardware manufacturer that sells MOF desiccant rotors, hybrid dehumidifiers, heat-recovery ventilation units and the CarbonSorV CO2-capture wheel, and its only web property is a Korean-language Cafe24 brochure site with no developer, docs, portal or integration link; every OpenAPI, GraphQL, MCP, agent-card, apis.json and .well-known path probed on aeolkorea.co.kr and www.aeolkorea.co.kr returns the same ~780-byte Cafe24 "CUPID" JavaScript cookie interstitial - including a negative-control path that cannot exist, which proves the origin is a catch-all and that none of those 200s is a served document - while no api./docs./developer./iot. subdomain resolves, no GitHub organization exists under aeol, aeolkorea or aeol-korea, and npm, PyPI, RubyGems, crates.io, Packagist and NuGet return zero first-party packages.
  evidence:
  - status: 200
    url: https://www.aeolkorea.co.kr/
  - status: 200
    url: https://www.aeolkorea.co.kr/openapi.json
  - status: 200
    url: https://www.aeolkorea.co.kr/.well-known/agent-card.json
  - status: 200
    url: https://www.aeolkorea.co.kr/.well-known/aeol-negative-control-7f3ab91c.json
  - status: 404
    url: https://api.github.com/orgs/aeolkorea
  - status: 404
    url: https://pypi.org/pypi/aeol/json
  reason: not-a-software-company
  state: none
created: '2026-09-10'
description: 'AEOL (AEOL KOREA Co., Ltd. / 주식회사 에이올코리아) is a South Korean advanced-materials and climate-technology manufacturer founded in February 2018 out of the Korea University Campus Town programme and headquartered in Seongnam, Gyeonggi Province. The company holds a twenty-year exclusive licence from the Korea Research Institute of Chemical Technology to manufacture and sell Metal-Organic Framework (MOF) materials, and was the first Korean firm to commercialise MOF production at scale. It turns that porous-adsorbent chemistry into physical equipment: MOF desiccant rotors and hybrid dehumidifiers that regenerate at low temperature instead of using refrigerant compression, all-in-one units combining heat-recovery ventilation with UV-LED and HEPA air purification and auxiliary cooling, harmful-gas and odour adsorption products such as the Red Dot-awarded Mofresh Mini, and the CarbonSorV rotary wheel for continuous CO2 capture shown at CES 2025. AEOL won a CES 2024 Innovation Award and
  the FIX 2024 Grand Innovation Award, has raised roughly USD 10-23 million from investors including KU Startup, BlissVine Ventures, JCGI, KNET Investment Partners and NH Venture Investment, and sells through appliance-maker R&D partnerships and distribution agreements in North America and New Zealand. AEOL sells hardware and materials, not software: it operates a single Korean-language Cafe24-hosted corporate site with no developer section, publishes no API documentation, SDK, webhook or machine-readable API contract of any kind, and maintains no public code repositories or package-registry releases.'
layout: provider
modified: '2026-09-10'
name: AEOL
nav: Providers
network: true
overview: AEOL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advanced Materials, Metal-Organic Frameworks, Air Purification, and Ventilation.
random_paper: 17
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 3.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aeol/aeol-2026-10-11T092927.png
security:
- kind: domain-security
  name: AEOL Domain Security
  slug: aeol-domain-security
  summary_line: TLSv1.2
slug: aeol
tags:
- Company
- Advanced Materials
- Metal-Organic Frameworks
- Air Purification
- Ventilation
- Dehumidification
- Carbon Capture
- HVAC
- Manufacturing
- South Korea
website: https://www.aeolkorea.co.kr/
---
