---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/unnatural-products/security/unnatural-products-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unnatural-products-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.unnaturalproducts.com/news
- group: company
  title: ''
  type: Website
  url: https://www.unnaturalproducts.com/
- group: company
  title: ''
  type: About
  url: https://www.unnaturalproducts.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.unnaturalproducts.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unnatural-products
created: '2026-07-17'
description: Unnatural Products (UNP) is a Santa Cruz, California biotechnology company founded in 2017 by UC Santa Cruz alumni Cameron Pye and Joshua Schwochert. The company operates a drug-discovery platform for synthetic macrocyclic peptides, combining data science, machine learning, and parallel chemical synthesis to rapidly optimize potency, selectivity, and passive membrane permeability against traditionally "undruggable" targets that sit between small molecules and biologics. UNP works primarily through pharmaceutical research collaborations, including partnerships with Novartis, Merck, Argenx, and BridgeBio, and has raised approximately $38.4M. Surfaced as a portfolio company of Wing Venture Capital, it exposes no public API or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unnatural-products.png
layout: provider
modified: '2026-10-06'
name: Unnatural Products
nav: Providers
network: true
overview: 'Unnatural Products is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Peptides, and Pharmaceuticals.


  Unnatural Products'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unnatural-products/unnatural-products-2026-09-02T165207.png
security:
- kind: domain-security
  name: Unnatural Products Domain Security
  slug: unnatural-products-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unnatural-products
tags:
- Company
- Biotechnology
- Drug Discovery
- Peptides
- Pharmaceuticals
- Machine Learning
- Life Sciences
website: https://www.unnaturalproducts.com/
---
