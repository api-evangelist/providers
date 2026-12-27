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
  href: https://artifacts.apis.io/shine-technologies/security/shine-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shine-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shinefusion.com/
- group: company
  title: ''
  type: Blog
  url: https://www.shinefusion.com/insights-updates
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shinefusion.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shinefusion.com/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/shine-technologies/llms/shine-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shine-technologies-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/shine-technologies-stock
- group: commercial
  href: https://artifacts.apis.io/shine-technologies/terms/shine-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shine-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shine-technologies/privacy/shine-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shine-technologies-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/shine-technologies/data-license/shine-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shine-technologies-data-license.yml
coverage:
  checked: '2026-08-27'
  detail: SHINE Technologies manufactures fusion neutron systems and radiopharmaceuticals (lutetium-177, molybdenum-99) — its 273-URL sitemap has no developer, API, docs or integration section at all, and neither candidate GitHub org holds a single public repo, so there is no software product for an API to sit on.
  evidence:
  - status: 200
    url: https://www.shinefusion.com/sitemap.xml
  - status: 404
    url: https://www.shinefusion.com/openapi.json
  - status: 404
    url: https://www.shinefusion.com/llms.txt
  - status: 404
    url: https://www.shinefusion.com/developers
  - status: 404
    url: https://www.shinefusion.com/.well-known/agent-card.json
  - status: 404
    url: https://www.phoenixneutronimaging.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/users/shine-technologies/repos
  reason: not-a-software-company
  state: none
created: '2026-08-27'
description: 'SHINE Technologies is a privately held fusion technology company founded in 2010 and headquartered in Janesville, Wisconsin, that operates fusion neutron generators at industrial scale. High-current particle beams strike a tritium gas target to produce an intense neutron flux, which SHINE applies across four staged business phases: neutron imaging and radiation-effects testing (the Phoenix Imaging Center, the FLARE 14 MeV radiation-effects service, and a nuclear fuel scanner), medical isotope production (Cassiopeia, which makes the non-carrier-added lutetium-177 product Ilumira, and Chrysalis, a molybdenum-99 facility backed by a conditional $263M U.S. Department of Energy loan), used nuclear fuel recycling (the REDUCE process, with partners including Orano and Deep Isolation), and ultimately fusion energy. SHINE designs and manufactures its own particle accelerators, fusion targets and radiochemical processing systems, and merged with Phoenix LLC in 2022. It is a manufacturer
  of hardware and radiopharmaceuticals rather than a software company, and publishes no public API, SDK, developer portal or machine-readable contract of any kind.'
image: https://cdn.prod.website-files.com/63bc8628e53c0011f41ce702/6425da2ac24561fe6ff4a9e6_ST-Open-Graph-Image.jpg
layout: provider
modified: '2026-08-27'
name: SHINE Technologies
nav: Providers
network: true
overview: 'SHINE Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fusion, Nuclear, Medical Isotopes, and Radiopharmaceuticals.


  SHINE Technologies'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shine-technologies/shine-technologies-2026-09-02T155209.png
security:
- kind: domain-security
  name: SHINE Technologies Domain Security
  slug: shine-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shine-technologies
tags:
- Company
- Fusion
- Nuclear
- Medical Isotopes
- Radiopharmaceuticals
- Neutron Imaging
- Energy
- Advanced Manufacturing
- Healthcare
- Non-Destructive Testing
website: https://www.shinefusion.com/
---
