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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/synonym/security/synonym-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synonym-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synonym.bio
- group: company
  title: ''
  type: Blog
  url: https://synonym.bio/insights
- group: operate
  title: ''
  type: Support
  url: https://synonym.bio/contact-us
created: '2026-07-17'
description: Synonym (rebranding to Roebling) is a biomanufacturing infrastructure and finance company founded in 2022 by Edward Shenderovich and Joshua Lachter and backed by Andreessen Horowitz (a16z). It develops, finances, and builds commercial-scale bio-manufacturing facilities to give synthetic biology producers flexible fermentation capacity, and it operates bioproduction tools including a techno-economic modeling suite (TEA/FEL-1/FEL-2 engines) and the Capacitor-powered Match platform that connects clients with production capacity. As of this profile Synonym publishes only a marketing website and private product surfaces; it exposes no public developer API, OpenAPI, documentation portal, or /.well-known discovery surface.
image: https://framerusercontent.com/images/pOAldo5BYdU3no8KU4Hs13kMkaw.svg
layout: provider
modified: '2026-07-21'
name: Synonym
nav: Providers
network: true
overview: 'Synonym is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biomanufacturing, Synthetic Biology, Biotechnology, and Bioprocess.


  Synonym''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 37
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
screenshot: https://apis.io/screenshots/synonym/synonym-2026-09-02T161503.png
security:
- kind: domain-security
  name: Synonym Domain Security
  slug: synonym-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: synonym
tags:
- Company
- Biomanufacturing
- Synthetic Biology
- Biotechnology
- Bioprocess
- Infrastructure Finance
website: https://synonym.bio
---
