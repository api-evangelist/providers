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
  type: Blog
  url: https://iolyx.com/news/
- group: auth
  href: https://artifacts.apis.io/iolyx-therapeutics/security/iolyx-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iolyx-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iolyx.com/
coverage:
  checked: '2026-08-23'
  detail: Iolyx is a clinical-stage drug developer whose entire web presence is a six-page WordPress marketing site (Home, Pipeline, Team, News, Media, Contact) with zero blog posts, no developer or API section, no GitHub organization, and no package on any public registry — the only machine-readable thing on iolyx.com is the stock WordPress /wp-json/ discovery document the hosting stack serves by default, which is not a product API.
  evidence:
  - status: 200
    url: https://iolyx.com/
  - status: 404
    url: https://iolyx.com/openapi.json
  - status: 404
    url: https://iolyx.com/llms.txt
  - status: 404
    url: https://iolyx.com/.well-known/agent-card.json
  - status: 200
    url: https://iolyx.com/wp-json/
  - status: 404
    url: https://api.github.com/orgs/iolyx-therapeutics
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Iolyx Therapeutics, Inc. is a privately held, clinical-stage biopharmaceutical company headquartered in Burlingame, California, working at what it calls the intersection of immunology and ophthalmology — "immuno-ophthalmology". The company develops immunomodulatory therapeutics that target ocular inflammation at its source, using what it describes as innovative pathways and tailored formulations for precise delivery to the relevant ocular tissues, positioned as an alternative to conventional steroids and broad immunosuppressants. Its lead asset, ILYX-002, is in trials for autoimmune-associated dry eye disease; the company announced Phase 2 results in May 2025 and, in December 2025, a strategic agreement with Laboratoires Théa to develop and commercialize ILYX-002 alongside Series B funding for its retinal pipeline. The stated pipeline spans front-of-eye indications (dry eye, ocular allergy, rosacea, uveitis) and back-of-eye indications (age-related macular degeneration, diabetic
  retinopathy, posterior uveitis). Iolyx is a drug developer rather than a software vendor: it operates a six-page WordPress marketing site at iolyx.com and publishes no public API, developer portal, SDK, or machine-readable specification.'
image: https://iolyx.com/wp-content/uploads/2023/10/iolyx-logo.png
layout: provider
modified: '2026-10-06'
name: Iolyx Therapeutics
nav: Providers
network: true
overview: 'Iolyx Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biotechnology, Pharmaceuticals, and Life Sciences.


  Iolyx Therapeutics'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/iolyx-therapeutics/iolyx-therapeutics-2026-09-02T145919.png
security:
- kind: domain-security
  name: Iolyx Therapeutics Domain Security
  slug: iolyx-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iolyx-therapeutics
tags:
- Company
- Healthcare
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Ophthalmology
- Immunology
- Clinical Trials
website: https://iolyx.com/
---
