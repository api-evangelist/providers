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
- description: AI‑facilitated meeting facilitator API
  name: ntable API
  slug: ntable-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ntable-kr/hosts/ntable-kr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ntable-kr-hosts.yml
- group: other
  href: https://artifacts.apis.io/ntable-kr/vendors/ntable-kr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ntable-kr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ntable-kr/security/ntable-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ntable-kr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ntable.kr/
- group: docs
  title: ''
  type: Documentation
  url: https://app.ntable.kr
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.ntable.kr
- group: docs
  title: ''
  type: APIReference
  url: https://app.ntable.kr
- group: start
  title: ''
  type: GettingStarted
  url: https://app.ntable.kr?from=nav
- group: commercial
  title: ''
  type: Pricing
  url: https://app.ntable.kr
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable despite probing known hosts and documentation pages.
  evidence:
  - status: 405
    url: https://app.ntable.kr/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: ntable provides an AI‑facilitated meeting facilitator that structures meetings, observes, suggests, and records decisions as structured data. It aims to enforce four good‑meeting conditions through AI, helping participants focus on decisions while the AI handles facilitation and documentation. The service targets teams seeking efficient, AI‑enhanced collaboration.
image: https://ntable.kr/og-image.png
layout: provider
modified: '2026-11-19'
name: ntable
nav: Providers
network: true
overview: 'ntable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Meeting, Facilitation, and Collaboration.


  ntable''s developer surface includes documentation, API reference, getting-started guide, pricing, and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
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
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ntable Domain Security
  slug: ntable-kr-domain-security
  summary_line: TLSv1.3
slug: ntable-kr
tags:
- Company
- Artificial Intelligence
- Meeting
- Facilitation
- Collaboration
- Productivity
website: https://ntable.kr/
---
