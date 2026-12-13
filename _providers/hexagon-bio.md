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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/hexagon-bio/security/hexagon-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hexagon-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hexagonbio.com
- group: company
  title: ''
  type: Blog
  url: https://www.hexagonbio.com/news/
created: '2026-07-17'
description: 'Hexagon Bio is a Menlo Park, California biotechnology company developing novel payloads for antibody-drug conjugates (ADCs) in oncology. The company designs next-generation ADC payloads intended to overcome resistance to current payloads and to expand the range of cancer indications ADCs can treat. Backed by SoftBank Vision Fund, Hexagon Bio operates a therapeutics pipeline and research platform rather than a public developer program: it publishes no API, SDK, or developer documentation surface. This profile was surfaced as a portfolio-company lead and enriched from Hexagon Bio''s own public website (company, pipeline, science/platform, and news pages).'
image: https://www.hexagonbio.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Hexagon Bio
nav: Providers
network: true
overview: 'Hexagon Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Biotechnology, Oncology, and Antibody-Drug Conjugates.


  Hexagon Bio''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.47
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
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hexagon-bio/hexagon-bio-2026-07-25T221114.png
security:
- kind: domain-security
  name: Hexagon Bio Domain Security
  slug: hexagon-bio-domain-security
  summary_line: TLSv1.3
slug: hexagon-bio
tags:
- Company
- Health Tech
- Biotechnology
- Oncology
- Antibody-Drug Conjugates
- Drug Discovery
- Therapeutics
website: https://www.hexagonbio.com
---
