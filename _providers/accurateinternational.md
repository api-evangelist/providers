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
  href: https://artifacts.apis.io/accurateinternational/security/accurateinternational-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accurateinternational-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.bio-accurate.com/
- group: company
  title: ''
  type: Blog
  url: https://en.bio-accurate.com/news/dynamic/
- group: agent
  href: https://artifacts.apis.io/accurateinternational/llms/accurateinternational-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accurateinternational-llms.txt
coverage:
  checked: '2026-09-06'
  detail: ACCURATE is a Guangzhou organoid biotech selling culture media, microfluidic chips, detectors and clinical drug-sensitivity testing — its only digital assets (the AOD Tronchip organoid database and a 2024 cancer AI model) are internal R&D tooling with no public interface, and bio-accurate.com has no developer section, no /.well-known/ documents on either host, and no api/db/data/developer subdomain in DNS.
  evidence:
  - status: 200
    url: https://en.bio-accurate.com/
  - status: 404
    url: https://en.bio-accurate.com/.well-known/agent-card.json
  - status: 404
    url: https://en.bio-accurate.com/.well-known/api-catalog
  - status: 404
    url: https://www.bio-accurate.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-09-06'
description: 'Accurate International Biotechnology (trading as ACCURATE, 广州创芯国际生物科技有限公司) is a Guangzhou, China biotechnology company founded in 2018 that builds the full industry chain around organoid technology for cancer precision medicine, new drug research and regenerative medicine. Its products are wet-lab reagents, instruments and consumables rather than software: Accuroid organoid culture media, the AccuArray microarray organoid chip, the AOMF microfluidic organoid chip and 3D bioprinter, the AccuLumi high-throughput chemiluminescence detector, and Accuauto automated organoid culture workstations. On top of those it sells services — BUDcare and BUDhealth patient-derived tumor organoid drug-sensitivity testing delivered through Guangzhou Chuangxin Independent Clinical Laboratory, and organoid-model new-drug R&D services for pharma — and reports 32,000+ organoid cultures, 5,000+ tumor organoid models, 200+ clinical collaborators and 100+ filed patents. It holds subsidiaries in Beijing,
  Shanghai and Macau plus a European entity, and has raised Pre-A (2020), Series A (2021), a 100M RMB Pre-B (2022) and a Series B (2024). ACCURATE describes internal digital assets — the AOD Tronchip organoid database launched in 2023 and a cancer "deep-thinking" AI model built in 2024 — but publishes no developer portal, API reference, SDK, CLI, status page or public GitHub organization, and no OpenAPI, AsyncAPI, GraphQL, MCP or A2A agent-card surface was found on any host it operates.'
image: https://en.bio-accurate.com/dist/images/logo.png
layout: provider
modified: '2026-09-06'
name: Accurate International
nav: Providers
network: true
overview: 'Accurate International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Precision Medicine, and Oncology.


  Accurate International''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.19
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accurateinternational/accurateinternational-2026-10-11T092618.png
security:
- kind: domain-security
  name: Accurate International Domain Security
  slug: accurateinternational-domain-security
  summary_line: TLSv1.3
slug: accurateinternational
tags:
- Company
- Biotechnology
- Life Sciences
- Precision Medicine
- Oncology
- Organoids
- Laboratory Instruments
- Clinical Diagnostics
- Drug Discovery
- China
website: https://en.bio-accurate.com/
---
