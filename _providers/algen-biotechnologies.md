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
- group: other
  href: https://artifacts.apis.io/algen-biotechnologies/hosts/algen-biotechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algen-biotechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/algen-biotechnologies/vendors/algen-biotechnologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algen-biotechnologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/algen-biotechnologies/security/algen-biotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algen-biotechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.algenbio.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.algenbio.com/news
- group: company
  title: ''
  type: AboutUs
  url: https://www.algenbio.com/about-us
created: '2026-12-09'
description: Algen Biotechnologies (Algen Bio) is a Y Combinator-backed drug discovery company that originated in the UC Berkeley laboratory of Nobel Laureate Jennifer Doudna. It combines AlgenCRISPR, a proprietary next-generation CRISPR gene-modulation system, with AlgenBrain, an AI foundation model platform trained on dynamic gene expression changes across disease progression, to reverse engineer disease trajectories and discover therapeutics for diseases with high unmet need. The company publishes no public API or developer documentation.
image: https://cdn.prod.website-files.com/658126fa2ed7aa5f5ff32aef/658135d8422e8347c5c25621_logo.svg
layout: provider
modified: '2026-12-09'
name: Algen Biotechnologies
nav: Providers
network: true
overview: Algen Biotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, CRISPR, and Artificial Intelligence.
random_paper: 2
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 12.1
      score: 2.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Algen Biotechnologies Domain Security
  slug: algen-biotechnologies-domain-security
  summary_line: TLSv1.3 · HSTS
slug: algen-biotechnologies
tags:
- Company
- Biotechnology
- Drug Discovery
- CRISPR
- Artificial Intelligence
- Gene Modulation
- Life Sciences
website: https://www.algenbio.com/
---
