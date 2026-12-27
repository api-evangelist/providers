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
  url: https://www.helixnano.com/news/
- group: auth
  href: https://artifacts.apis.io/helix-nano/security/helix-nano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helix-nano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helixnano.com
- group: company
  title: ''
  type: Careers
  url: https://www.helixnano.com/careers
created: '2026-07-17'
description: Helix Nano (HelixNano) is a Boston-based biotechnology company developing new ways to manipulate messenger RNA (mRNA) — the molecule that carries instructions from genes to the cell's protein-making machinery. Backed by DCVC since 2017, the company has developed techniques to improve the effectiveness and specificity of mRNA vaccines, including a next-generation COVID-19 vaccine engineered to resist viral mutation. HelixNano is now pursuing a broader vision of self-designing, adaptive therapeutics — drugs that could improve with every patient and, ideally, require only a single dose. The company operates out of 5 Channel Center Street in Boston, Massachusetts, and remains at an early, largely stealth stage with no public developer program or API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helix-nano.png
layout: provider
modified: '2026-10-06'
name: Helix Nano
nav: Providers
network: true
overview: 'Helix Nano is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, mRNA, Vaccines, and Therapeutics.


  Helix Nano''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/helix-nano/helix-nano-2026-07-25T220919.png
security:
- kind: domain-security
  name: Helix Nano Domain Security
  slug: helix-nano-domain-security
  summary_line: TLSv1.3 · HSTS
slug: helix-nano
tags:
- Company
- Biotechnology
- mRNA
- Vaccines
- Therapeutics
- Life Sciences
- Drug Discovery
website: https://www.helixnano.com
---
