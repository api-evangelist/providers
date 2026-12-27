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
- group: company
  title: ''
  type: Website
  url: https://www.primmunerx.com/
- group: company
  title: ''
  type: Blog
  url: https://www.primmunerx.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.primmunerx.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.primmunerx.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/primmune-therapeutics/llms/primmune-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primmune-therapeutics-llms.txt
- group: auth
  href: https://artifacts.apis.io/primmune-therapeutics/security/primmune-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primmune-therapeutics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/primmune-therapeutics/privacy/primmune-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/primmune-therapeutics-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: 'Primmune is a clinical-stage drug developer whose product is the oral TLR7 agonist PRTX007, not software: its single public host www.primmunerx.com is a WordPress marketing and investor site where /openapi.json, /swagger.json, /api-docs, /graphql, /mcp and every /.well-known/ path return 404, and the only machine-readable surfaces are a Yoast-generated /llms.txt listing team and press-release pages and WordPress''s stock /wp-json/ CMS endpoint, which is theme infrastructure rather than an API the company publishes.'
  evidence:
  - status: 404
    url: https://www.primmunerx.com/openapi.json
  - status: 404
    url: https://www.primmunerx.com/graphql
  - status: 404
    url: https://www.primmunerx.com/.well-known/agent-card.json
  - status: 200
    url: https://www.primmunerx.com/llms.txt
  - status: 200
    url: https://www.primmunerx.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Primmune Therapeutics is a clinical-stage biotechnology company headquartered in Carlsbad, California, developing systemic cancer immunotherapies designed to activate the immune system in a precise and controlled manner. Its lead program, PRTX007, is an orally administered, systemically active small-molecule agonist of toll-like receptor 7 (TLR7) engineered to activate plasmacytoid dendritic cells so they produce interferons, enhance antigen presentation, recruit natural killer cells and support cytotoxic T cell expansion, while minimizing pro-inflammatory signaling. The company was founded by researchers in oral small-molecule drug design and immune agonist pharmacology and has completed Phase 1 evaluation in healthy volunteers. Primmune operates no developer program and publishes no API product, SDK, or interface contract; its public web presence is a WordPress marketing and investor-relations site, whose only machine-readable surfaces are the Yoast-generated /llms.txt and
  WordPress's default /wp-json/ CMS endpoint.
image: https://www.primmunerx.com/wp-content/uploads/2017/12/cropped-primmune-favicon-192x192.png
layout: provider
modified: '2026-08-26'
name: Primmune Therapeutics
nav: Providers
network: true
overview: 'Primmune Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Clinical Stage, and Immunotherapy.


  Primmune Therapeutics'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/primmune-therapeutics/primmune-therapeutics-2026-09-02T152026.png
security:
- kind: domain-security
  name: Primmune Therapeutics Domain Security
  slug: primmune-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: primmune-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Clinical Stage
- Immunotherapy
- Oncology
- Life Sciences
- Drug Discovery
website: https://www.primmunerx.com/
---
