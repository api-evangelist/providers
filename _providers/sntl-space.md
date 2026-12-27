---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SNTL provides a board member and advisor service platform; API details are not publicly documented.
  name: SNTL API
  slug: sntl-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sntl-space/llms/sntl-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sntl-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/sntl-space/well-known/sntl-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sntl-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/sntl-space/hosts/sntl-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sntl-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/sntl-space/vendors/sntl-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sntl-space-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sntl-space/security/sntl-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sntl-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sntl.space/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sntl.space/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sntl.space/terms
- group: start
  title: ''
  type: Login
  url: https://app.sntl.space/
coverage:
  checked: '2026-11-25'
  detail: Provider's documentation is not publicly available; attempts to locate OpenAPI, AsyncAPI, GraphQL, or other specs returned 404 on all known hosts.
  evidence:
  - status: 404
    url: https://sntl.space/openapi.json
  - status: 404
    url: https://app.sntl.space/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: SNTL is a board member and advisor service for deep‑tech founders, offering strategic guidance on business plans, go‑to‑market strategies, funding, sales team building, and overall C‑level operations. The founder leverages rocket‑science expertise to help startups navigate technical and commercial challenges, positioning them for growth and investment.
image: https://sntl.space/og/og-default.png
layout: provider
modified: '2026-11-24'
name: SNTL
nav: Providers
network: true
overview: SNTL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advisory, Deep Tech, Board Member, and Startups.
random_paper: 18
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SNTL Domain Security
  slug: sntl-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sntl-space
tags:
- Company
- Advisory
- Deep Tech
- Board Member
- Startups
website: https://sntl.space/
---
