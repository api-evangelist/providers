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
- description: aSim provides a platform to create and share mini‑apps. The developer portal is at https://asim.sh/developer but no machine‑readable contract was found.
  name: aSim API
  slug: asim-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/asim/well-known/asim-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asim-well-known.yml
- group: other
  href: https://artifacts.apis.io/asim/hosts/asim-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asim-hosts.yml
- group: other
  href: https://artifacts.apis.io/asim/vendors/asim-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asim-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asim.sh/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asim.sh/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://asim.sh/login
- group: auth
  href: https://artifacts.apis.io/asim/security/asim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asim.sh/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://asim.sh/mcp
  - status: 200
    url: https://asim.sh/
  reason: partner-login
  state: gated
created: '2026-12-09'
description: 'aSim is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
image: https://s.asim.sh/og-16.png
layout: provider
modified: '2026-12-09'
name: aSim
nav: Providers
network: true
overview: aSim is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mini Apps and Community.
random_paper: 26
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: aSim Domain Security
  slug: asim-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: asim
tags:
- Mini Apps
- Community
website: https://asim.sh/
---
