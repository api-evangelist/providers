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
api_count: 1
apis:
- description: Public API (none discovered)
  name: Trigemxbio API
  slug: trigemxbio-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/trigemxbio/hosts/trigemxbio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trigemxbio-hosts.yml
- group: other
  href: https://artifacts.apis.io/trigemxbio/vendors/trigemxbio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trigemxbio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://trigemxbio.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://trigemxbio.com/team/2598/
- group: auth
  href: https://artifacts.apis.io/trigemxbio/security/trigemxbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trigemxbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trigemxbio.com
created: '2026-12-14'
description: TriGemX Bio is a biopharmaceutical company focused on developing innovative treatments for migraine and other neurological disorders. Leveraging deep expertise in neural signaling pathways, the company advances its lead asset Elismetrep through Phase 3 trials, aiming to provide an effective, easy‑to‑use, first‑in‑class medication. Based in New York City, TriGemX Bio combines world‑leading neuroscience research with experienced drug development to address major health challenges.
image: https://trigemxbio.com/wp-content/uploads/2026/09/trigemx-logo-no-bio-e1790183632898.png
layout: provider
modified: '2026-12-14'
name: Trigemxbio
nav: Providers
network: true
overview: Trigemxbio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Biopharma, Neurology, Migraine, and New York.
random_paper: 2
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trigemxbio Domain Security
  slug: trigemxbio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trigemxbio
tags:
- Biotechnology
- Biopharma
- Neurology
- Migraine
- New York
website: https://trigemxbio.com
---
