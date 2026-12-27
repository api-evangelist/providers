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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/oblenio-bio/security/oblenio-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oblenio-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.obleniobio.com
created: '2026-07-17'
description: Oblenio Bio is a clinical-stage biotechnology company developing tri-specific antibody immunotherapies for refractory autoimmune diseases. Its lead candidate, LBL-051, is a tri-specific T-cell engager targeting BCMA, CD19, and CD3 to deplete B-cells and pursue long-term, drug-free remission and immune reset for patients. Founded with support from Aditum Bio and surfaced through the GV portfolio, Oblenio Bio operates in the life-sciences sector and does not currently publish a public developer or API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oblenio-bio.png
layout: provider
modified: '2026-07-20'
name: Oblenio Bio
nav: Providers
network: true
overview: Oblenio Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Immunotherapy, and Autoimmune.
random_paper: 23
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.1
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
screenshot: https://apis.io/screenshots/oblenio-bio/oblenio-bio-2026-08-07T185903.png
security:
- kind: domain-security
  name: Oblenio Bio Domain Security
  slug: oblenio-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oblenio-bio
tags:
- Company
- Life Sciences
- Biotechnology
- Immunotherapy
- Autoimmune
- Clinical Stage
- Therapeutics
website: https://www.obleniobio.com
---
