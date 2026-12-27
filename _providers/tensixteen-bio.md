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
  href: https://artifacts.apis.io/tensixteen-bio/security/tensixteen-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tensixteen-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tensixteen.bio/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tensixteenbio
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tensixteenbio
created: '2026-07-17'
description: TenSixteen Bio is a San Francisco-based clinical-stage biotechnology company pioneering the study of somatic mosaicism and clonal hematopoiesis of indeterminate potential (CHIP) to discover and develop novel therapeutics for age-related diseases including cancer and cardiovascular disease. Founded by CEO Mark Chao and launched in 2022 with a $40M Series A from Foresite Capital and GV (formerly Google Ventures), the company combines human genetics, functional genomics and next-generation-sequencing (NGS) based assays to identify CHIP-linked mutations and translate them into companion diagnostics and precision-medicine treatments. This profile was added to the API Evangelist network as a portfolio-company lead; as a therapeutics and diagnostics company it publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tensixteen-bio.png
layout: provider
modified: '2026-07-21'
name: TenSixteen Bio
nav: Providers
network: true
overview: TenSixteen Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Precision Medicine, and Genomics.
random_paper: 14
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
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
screenshot: https://apis.io/screenshots/tensixteen-bio/tensixteen-bio-2026-10-11T194435.png
security:
- kind: domain-security
  name: TenSixteen Bio Domain Security
  slug: tensixteen-bio-domain-security
  summary_line: TLSv1.3
slug: tensixteen-bio
tags:
- Company
- Life Sciences
- Biotechnology
- Precision Medicine
- Genomics
- Clonal Hematopoiesis
- Therapeutics
- Diagnostics
website: https://tensixteen.bio/
---
