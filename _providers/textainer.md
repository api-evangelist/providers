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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/textainer/hosts/textainer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/textainer-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.textainer.com/news/news-release-2025-12-16
- group: other
  title: ''
  type: Leadership
  url: https://www.textainer.com/company/team
- group: auth
  href: https://artifacts.apis.io/textainer/security/textainer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/textainer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/textainer/security/textainer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textainer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.textainer.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.textainer.com/company/about-textainer
- group: operate
  title: ''
  type: Support
  url: https://www.textainer.com/contact
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at https://api.textainer.com/openapi.json (connection failed).
  evidence:
  - status: failed
    url: https://api.textainer.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Textainer is a global leader in intermodal container leasing, sales, and recovery, providing high‑quality equipment and services to customers worldwide. The company operates a diverse fleet of standard dry freight, high‑cube, open‑top, and refrigerated containers, delivering them to key demand locations with competitive rates. Textainer also offers a resale marketplace for containers and manages container recovery for assets from former lessees. Its operations span multiple continents, supporting logistics and supply‑chain needs across the shipping industry.
layout: provider
modified: '2026-12-14'
name: Textainer
nav: Providers
network: true
overview: 'Textainer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Containers, Leasing, Logistics, Shipping, and Intermodal.


  Textainer''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 8.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Textainer Domain Security
  slug: textainer-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Textainer Trust Center
  slug: textainer-trust-center
  summary_line: trust center published
slug: textainer
tags:
- Containers
- Leasing
- Logistics
- Shipping
- Intermodal
- Company
website: https://www.textainer.com
---
