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
  href: https://artifacts.apis.io/abcellera/security/abcellera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abcellera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.abcellera.com
- group: other
  title: ''
  type: Technology
  url: https://www.abcellera.com/technology
- group: other
  title: ''
  type: Pipeline
  url: https://www.abcellera.com/pipeline
- group: company
  title: ''
  type: Partnerships
  url: https://www.abcellera.com/partnerships
- group: other
  title: ''
  type: Publications
  url: https://www.abcellera.com/publications
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.abcellera.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.abcellera.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.abcellera.com/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AbCellera
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abcellera-biologics-inc-
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AbCellera
created: '2026-05-23'
description: 'AbCellera (NASDAQ: ABCL) is a Vancouver-based antibody discovery and development company that integrates biology, computation, and engineering to develop antibody-based medicines. Its technology platform combines high-throughput single-cell antibody screening, GPCR and ion-channel capabilities, bispecifics, antibody-drug conjugates, structure-based design, and AI for sequence and structure analysis. The company operates a hybrid business model with a co-development partner network (40+ partners and 100+ antibody drug programs since 2015) alongside a growing wholly-owned pipeline that includes ABCL635 (non-hormonal vasomotor symptoms), ABCL575 (atopic dermatitis), ABCL688 (autoimmunity), and ABCL386 (oncology), plus 20+ discovery programs. AbCellera does not publish a public API or developer portal; capabilities are delivered through partner collaborations and contract terms.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abcellera.png
layout: provider
modified: '2026-05-23'
name: AbCellera
nav: Providers
network: true
overview: AbCellera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Antibody Discovery, Biotechnology, Pharmaceuticals, Monoclonal Antibodies, and Bispecifics.
random_paper: 3
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
  coverage:
    artifact_dirs: 5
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abcellera/abcellera-2026-06-20T163148.png
security:
- kind: domain-security
  name: AbCellera Domain Security
  slug: abcellera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abcellera
tags:
- Antibody Discovery
- Biotechnology
- Pharmaceuticals
- Monoclonal Antibodies
- Bispecifics
- Antibody-Drug Conjugates
- GPCR
- Ion Channels
- Single Cell
- Immunology
- Oncology
- Celium
- Partnerships
- Vancouver
website: https://www.abcellera.com
---
