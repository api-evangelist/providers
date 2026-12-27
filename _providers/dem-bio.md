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
  href: https://artifacts.apis.io/dem-bio/security/dem-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dem-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dembiopharma.com/
- group: company
  title: ''
  type: Blog
  url: https://dembiopharma.com/news.html
- group: operate
  title: ''
  type: Support
  url: https://dembiopharma.com/contact.html
created: '2026-07-17'
description: DEM BioPharma is a Cambridge, Massachusetts biotechnology company developing first-in-class cancer therapeutics that target the signals solid tumors use to evade immune destruction. The company pioneers next-generation macrophage and innate-immune immunotherapies discovered through its proprietary CHoMP (Co-culture with Human Myeloid Phagocytes) functional-genomics platform, which uses CRISPR-based screening to identify novel "don't-eat-me" and activating targets on myeloid cells. DEM launched in 2022 with $70M in Series A financing and is backed by Longwood Fund, Emerson Collective, Pfizer Ventures, Astellas, and Insight Partners. Added to the API Evangelist network as a portfolio-company profile; DEM publishes no public developer or API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dem-bio.png
layout: provider
modified: '2026-07-18'
name: DEM Bio
nav: Providers
network: true
overview: 'DEM Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotech Therapeutics, Oncology, Immunotherapy, and Cancer.


  DEM Bio''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dem-bio/dem-bio-2026-07-25T211702.png
security:
- kind: domain-security
  name: DEM Bio Domain Security
  slug: dem-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dem-bio
tags:
- Company
- Biotech Therapeutics
- Oncology
- Immunotherapy
- Cancer
- CRISPR
- Drug Discovery
- Functional Genomics
- Macrophage
website: https://dembiopharma.com/
---
