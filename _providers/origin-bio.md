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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/origin-bio/security/origin-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/origin-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://origin.bio/
- group: other
  title: ''
  type: Company
  url: https://www.ycombinator.com/companies/origin-bio
created: '2026-07-17'
description: Origin Bio is a cancer-biology research company that generates spatial, molecular, and functional maps from patient tumor samples to study cancer in its native tissue context. Its platform combines a spatial genomics pipeline that maps gene expression while preserving tissue architecture, tissue phenotyping that grounds molecular findings in histology and protein measurements, and functional response testing that runs ex vivo drug and perturbation experiments on precision-cut tumor slices. On top of this proprietary sequencing and spatial-transcriptomics data the company trains multimodal AI models for therapeutic target discovery, treatment-response prediction, and patient stratification. Origin Bio is a Y Combinator (Winter 2026) company. As of this profile the company publishes no public-facing API, developer documentation, or SDKs; this record is maintained in the API Evangelist network as a company profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/origin-bio.png
layout: provider
modified: '2026-07-20'
name: Origin Bio
nav: Providers
network: true
overview: Origin Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cancer Research, Spatial Genomics, and Transcriptomics.
random_paper: 7
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 4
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
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/origin-bio/origin-bio-2026-08-07T190941.png
security:
- kind: domain-security
  name: Origin Bio Domain Security
  slug: origin-bio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: origin-bio
tags:
- Company
- Biotechnology
- Cancer Research
- Spatial Genomics
- Transcriptomics
- Artificial Intelligence
- Life Sciences
- Y Combinator
website: https://origin.bio/
---
