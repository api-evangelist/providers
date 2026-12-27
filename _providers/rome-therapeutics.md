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
  href: https://artifacts.apis.io/rome-therapeutics/security/rome-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rome-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rometx.com
- group: company
  title: ''
  type: Blog
  url: https://rometx.com/press-releases/
created: '2026-07-17'
description: Rome Therapeutics is a Cambridge, Massachusetts biotechnology company developing therapies that target the "repeatome" — the vast repetitive, non-coding regions of the human genome (the "dark genome," including LINE-1 and other transposable elements) implicated in cancer and autoimmune disease. Its discovery engine pairs ROMEMap, a proprietary high-resolution database of annotated functional repeats, with ROMEQuant, a machine-learning method for quantifying repeat expression and prioritizing targets and biomarkers. Backed by a16z and GV, the company raised a $77M Series B (2021) plus a $72M Series B extension to advance its lead program into clinical development. These are internal research/data-science tools; the company publishes no public developer or web API. This profile was surfaced as a VC portfolio lead and enriched by the pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rome-therapeutics.png
layout: provider
modified: '2026-07-21'
name: Rome Therapeutics
nav: Providers
network: true
overview: 'Rome Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Genomics, Drug Discovery, and Oncology.


  Rome Therapeutics'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 5.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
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
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rome Therapeutics Domain Security
  slug: rome-therapeutics-domain-security
  summary_line: no transport/DNS hardening detected
slug: rome-therapeutics
tags:
- Company
- Biotechnology
- Genomics
- Drug Discovery
- Oncology
- Autoimmune
- Life Sciences
- Repeatome
website: https://rometx.com
---
