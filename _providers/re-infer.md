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
- description: Re:infer provides a B2B platform for hardware distribution, but no public machine‑readable API contract was found. The developer portal at https://b2b.reinfer.com/ lists services without technical API
  name: Re:infer API
  slug: reinfer-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/re-infer/hosts/re-infer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/re-infer-hosts.yml
- group: auth
  href: https://artifacts.apis.io/re-infer/security/re-infer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/re-infer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reinfer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://b2b.reinfer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.reinfer.com/servicios/
- group: operate
  title: ''
  type: Contact
  url: https://www.reinfer.com/contacto/
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.reinfer.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Re:infer is a Canary Islands based representation company that partners with top hardware and industrial supply brands. Founded in 1998, it offers professional distribution, sales, and support services for construction, maintenance, and DIY sectors. The firm emphasizes high‑quality products, customer‑centric service, and community commitment, operating from its headquarters in Las Palmas de Gran Canaria. It connects manufacturers with local retailers, providing catalogues, technical assistance, and tailored solutions for the building and industrial markets.
image: https://www.reinfer.com/wp-content/uploads/2023/08/IMG_6641-scaled.jpg
layout: provider
modified: '2026-11-30'
name: Re:infer
nav: Providers
network: true
overview: 'Re:infer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Distribution, Industrial, Hardware, and Canary Islands.


  Re:infer''s developer surface includes documentation and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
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
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Re:infer Domain Security
  slug: re-infer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: re-infer
tags:
- Company
- Distribution
- Industrial
- Hardware
- Canary Islands
website: https://www.reinfer.com/
---
