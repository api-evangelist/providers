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
- description: API reference for Fernish furniture rental platform
  name: Fernish API
  slug: fernish-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fernish/hosts/fernish-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fernish-hosts.yml
- group: other
  href: https://artifacts.apis.io/fernish/vendors/fernish-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fernish-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/fernish/security/fernish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fernish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fernish.com/
coverage:
  checked: '2026-12-01'
  detail: Fernish is a furniture rental service with no public API documented.
  evidence:
  - status: 200
    url: https://fernish.com/
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Fernish provides furniture rental services, offering customers flexible options to rent, rent‑to‑own, or purchase furniture for their homes. Their platform emphasizes sustainability by extending the lifecycle of furniture through shared usage, and they handle delivery, assembly, and returns. Fernish aims to simplify furnishing homes with a curated selection of living‑room, bedroom, office, and dining pieces, all backed by a user‑friendly online experience and customer support.
image: https://fernish.com/next_assets/ogimage.jpg
layout: provider
modified: '2026-12-01'
name: Fernish
nav: Providers
network: true
overview: Fernish is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Furniture, Rentals, Sustainability, and Homes.
random_paper: 31
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.12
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
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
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
security:
- kind: domain-security
  name: Fernish Domain Security
  slug: fernish-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fernish
tags:
- Company
- Furniture
- Rentals
- Sustainability
- Homes
website: https://fernish.com/
---
