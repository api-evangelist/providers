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
  href: https://artifacts.apis.io/cellanome/security/cellanome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellanome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cellanome.com
- group: operate
  title: ''
  type: Support
  url: https://cellanome.com/contact
created: '2026-07-17'
description: Cellanome is a life-sciences technology company building multimodal single-cell analysis instrumentation. Its R3200 Platform combines live-cell imaging with single-cell transcriptomics using proprietary CellCage technology to isolate, observe, and perturb individual cells and track their dynamics over time, with applications across neurobiology, immunology, cancer research, aging, and CRISPR screening. Cellanome is venture-backed (8vc, DCVC, General Catalyst, SV Angel, Wing Venture Capital) and surfaced in the API Evangelist network as a portfolio lead. As of this enrichment pass the company publishes a marketing and scientific-resources website but no public developer, API, or SDK surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cellanome.png
layout: provider
modified: '2026-07-18'
name: Cellanome
nav: Providers
network: true
overview: 'Cellanome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Single Cell Analysis, and Genomics.


  Cellanome''s developer surface includes support and 2 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.07
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cellanome/cellanome-2026-07-25T204852.png
security:
- kind: domain-security
  name: Cellanome Domain Security
  slug: cellanome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cellanome
tags:
- Company
- Life Sciences
- Biotechnology
- Single Cell Analysis
- Genomics
- Laboratory Instruments
- Scientific Research
website: https://cellanome.com
---
