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
  url: https://www.epibiologics.com/news
- group: company
  title: ''
  type: Website
  url: https://www.epibiologics.com
- group: company
  title: ''
  type: About
  url: https://www.epibiologics.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.epibiologics.com/contact
- group: auth
  href: https://artifacts.apis.io/epibiologics/security/epibiologics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epibiologics-domain-security.yml
created: '2026-07-17'
description: EpiBiologics is a clinical-stage biotechnology company based in San Mateo, California, developing bispecific antibodies for directed extracellular protein degradation. Its proprietary EpiTAC platform leverages an atlas of 270+ degradation-inducing cell-surface receptors to build tissue-selective therapies that degrade disease-causing proteins while sparing healthy tissue, targeting cancer, autoimmune, and other serious diseases. The company dosed its first patient with EPI-326 (an EGFR-driven solid-tumor bispecific) in a Phase 1 study in April 2026 and closed a $107M Series B round in January 2026. Backed by GV, EpiBiologics was added to the API Evangelist network as a portfolio-lead profile; it publishes a corporate website but no public developer/API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/epibiologics.png
layout: provider
modified: '2026-10-06'
name: EpiBiologics
nav: Providers
network: true
overview: 'EpiBiologics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Therapeutics, and Drug Discovery.


  EpiBiologics'' developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.8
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
screenshot: https://apis.io/screenshots/epibiologics/epibiologics-2026-07-25T213515.png
security:
- kind: domain-security
  name: EpiBiologics Domain Security
  slug: epibiologics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epibiologics
tags:
- Company
- Life Sciences
- Biotechnology
- Therapeutics
- Drug Discovery
- Protein Degradation
- Antibodies
- Oncology
website: https://www.epibiologics.com
---
