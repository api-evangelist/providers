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
    consent_identity: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Character Biosciences precision medicine platform
  name: Character Bio API
  slug: character-bio-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/character-biosciences/vendors/character-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/character-biosciences-vendors.yml
- group: other
  href: https://artifacts.apis.io/character-biosciences/hosts/character-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/character-biosciences-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
- group: auth
  href: https://artifacts.apis.io/character-biosciences/security/character-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/character-biosciences-domain-security.yml
- group: other
  title: ''
  type: coverage
  url: https://www.characterbio.com
created: '2026-10-08'
description: Character Biosciences is a biotechnology company focused on developing innovative therapies that target the underlying mechanisms of disease. The firm leverages advanced molecular biology and bioinformatics to create character-based therapeutic approaches, aiming to personalize treatment and improve patient outcomes. While still early in its development, the company is building a platform for integrating genomic data with drug discovery pipelines, positioning itself at the intersection of precision medicine and cutting‑edge biotech research.
layout: provider
modified: '2026-10-08'
name: Character Biosciences
nav: Providers
network: true
overview: Character Biosciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Precision Medicine, Genomics, Therapeutics, and Startups.
random_paper: 25
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 5
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/character-biosciences/character-biosciences-2026-11-03T123848.png
security:
- kind: domain-security
  name: Character Biosciences Domain Security
  slug: character-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: character-biosciences
tags:
- Biotechnology
- Precision Medicine
- Genomics
- Therapeutics
- Startups
website: https://www.nasdaqprivatemarket.com/
---
