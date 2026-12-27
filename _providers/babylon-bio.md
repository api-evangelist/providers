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
  href: https://artifacts.apis.io/babylon-bio/security/babylon-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/babylon-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://babylon.bio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/babylon-bio/
created: '2026-07-17'
description: Babylon Bio (Babylon Biosciences) is a San Francisco-based drug discovery and development company founded in 2023 and backed by Lux Capital. Staffed by experienced medicinal chemists and biologists with a track record of discovering FDA-approved medicines, the company develops therapeutics that rescue essential functions in the brain rather than clearing emergent pathology, leveraging a proprietary high-throughput assay platform with an early focus on neurodegenerative disease including Alzheimer's. It was surfaced as a portfolio company of Lux Capital and added to the API Evangelist network. As a private, pre-commercial biotech it publishes no public API, developer portal, or documentation surface at this time.
image: https://cdn.prod.website-files.com/660078e1a7370d500b5e719d/67e99045ff17f5c0923513db_babylon_hero.webp
layout: provider
modified: '2026-07-18'
name: Babylon Bio
nav: Providers
network: true
overview: Babylon Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Pharmaceuticals, and Therapeutics.
random_paper: 22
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
screenshot: https://apis.io/screenshots/babylon-bio/babylon-bio-2026-10-11T101403.png
security:
- kind: domain-security
  name: Babylon Bio Domain Security
  slug: babylon-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: babylon-bio
tags:
- Company
- Biotechnology
- Drug Discovery
- Pharmaceuticals
- Therapeutics
- Neuroscience
- Life Sciences
- Alzheimers
website: https://babylon.bio
---
