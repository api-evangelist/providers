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
  href: https://artifacts.apis.io/bota-biosciences/security/bota-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bota-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bota.bio/
- group: company
  title: ''
  type: About
  url: https://bota.bio/about-bota/
- group: other
  title: ''
  type: Technology
  url: https://bota.bio/bota-biofoundry/
- group: other
  title: ''
  type: Product
  url: https://bota.bio/performance-protein-solutions/
- group: other
  title: ''
  type: Brand
  url: https://www.heliagenesis.com/
- group: other
  title: ''
  type: Brand
  url: https://www.yuccaelements.com/
- group: operate
  title: ''
  type: Contact
  url: https://bota.bio/contact/
- group: company
  title: ''
  type: Blog
  url: https://bota.bio/bota-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://bota.bio/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/botabio
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/bota-biosciences-stock
- group: agent
  href: https://artifacts.apis.io/bota-biosciences/llms/bota-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bota-biosciences-llms.txt
coverage:
  checked: '2026-08-08'
  detail: Bota's only software product, the SAION AI platform at saion.ai, is a Flutter canvas application behind a login whose backend enforces an administrator-managed email and domain whitelist, so no reference, spec or signup is reachable without an approved account — saion.ai/openapi.json answers 200 but returns the same single-page-app shell as a nonsense control path, not a specification — while the corporate site bota.bio publishes marketing and news pages only.
  evidence:
  - status: 404
    url: https://bota.bio/openapi.json
  - status: 404
    url: https://bota.bio/.well-known/agent-card.json
  - status: 200
    url: https://saion.ai/openapi.json
  - status: 200
    url: https://saion.ai/robots.txt
  - status: 404
    url: https://api.github.com/orgs/botabio
  reason: customer-only-docs
  state: gated
created: '2026-08-08'
description: 'Bota Biosciences (Bota Bio, 恩和科技) is an industrial and synthetic biology company that applies AI-driven computation and laboratory automation to bio-manufacturing. Its in-house Bota Biofoundry and Cell2Cloud platforms combine computational algorithms, non-model industrial strain engineering, rapid iterative enzyme engineering and performance protein design to shorten design-build-test-learn cycles, and in March 2026 it launched SAION AI, a three-layer "Physical AI" platform (cognition, orchestration, execution) that drives laboratory hardware through a proprietary Biological Protocol Language. Bota commercializes this work as physical ingredients rather than software: Purtect bio-preservatives (nisin, natamycin, ε-poly-lysine, lysozyme), Prorylia biomimetic proteins and Re² Coffea Arabica peptides, sold through its HeliaGenesis food and nutrition brand and its YuccaElements personal care brand, with partnerships including BASF, Proya, Syensqo and Puratos. Founded in 2019 with
  operations in Hangzhou, China and the San Francisco Bay Area, Bota publishes no developer portal, no public API documentation, no SDKs and no machine-readable specification; its computational software is internal laboratory tooling and its SAION AI application is reachable only through a login with an administrator-managed account whitelist.'
image: https://bota.bio/wp-content/uploads/2024/08/bota-logo.png
layout: provider
modified: '2026-08-08'
name: Bota Biosciences
nav: Providers
network: true
overview: 'Bota Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Synthetic Biology, Biomanufacturing, and Industrial Biotechnology.


  Bota Biosciences'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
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
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bota-biosciences/bota-biosciences-2026-09-02T144942.png
security:
- kind: domain-security
  name: Bota Biosciences Domain Security
  slug: bota-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bota-biosciences
tags:
- Company
- Biotechnology
- Synthetic Biology
- Biomanufacturing
- Industrial Biotechnology
- Enzyme Engineering
- Ingredients
- Food and Nutrition
- Personal Care
- Artificial Intelligence
- China
website: https://bota.bio/
---
