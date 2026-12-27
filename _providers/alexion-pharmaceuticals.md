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
  href: https://artifacts.apis.io/alexion-pharmaceuticals/security/alexion-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alexion-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alexion.com
- group: company
  title: ''
  type: Website
  url: https://www.astrazeneca.com/our-therapy-areas/rare-disease.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/alxndgb
- group: agent
  href: https://artifacts.apis.io/alexion-pharmaceuticals/well-known/alexion-pharmaceuticals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alexion-pharmaceuticals-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alexion-pharmaceuticals/llms/alexion-pharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alexion-pharmaceuticals-llms.txt
description: Alexion Pharmaceuticals was a global biopharmaceutical company headquartered in Boston, Massachusetts, focused on developing life-transforming therapies for rare diseases. Founded in 1992, the company pioneered complement inhibition therapy and developed leading treatments for rare hematological and neurological conditions including Soliris (eculizumab) and Ultomiris (ravulizumab). AstraZeneca acquired Alexion in July 2021 for $39 billion, and the company now operates as Alexion, AstraZeneca Rare Disease. The combined entity maintains research programs in complement biology, hematology, nephrology, neurology, metabolic disorders, cardiology, and ophthalmology. Alexion's GitHub organization (alxndgb) hosts research tools including genomic data analysis platforms, precision medicine knowledge graphs, and rare disease target discovery systems.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alexion-pharmaceuticals.png
layout: provider
modified: '2026-06-20'
name: Alexion Pharmaceuticals
nav: Providers
network: true
overview: 'Alexion Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Rare Disease, Biopharmaceutical, Healthcare, and Genomics.


  Alexion Pharmaceuticals'' developer surface includes GitHub presence and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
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
screenshot: https://apis.io/screenshots/alexion-pharmaceuticals/alexion-pharmaceuticals-2026-07-25T195602.png
security:
- kind: domain-security
  name: Alexion Pharmaceuticals Domain Security
  slug: alexion-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alexion-pharmaceuticals
tags:
- Pharmaceuticals
- Rare Disease
- Biopharmaceutical
- Healthcare
- Genomics
- Complement Biology
- Hematology
- Neurology
website: https://alexion.com
---
