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
- description: API for Chordio services (no public contract discovered).
  name: Chordio API
  slug: chordio-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/chordio/hosts/chordio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chordio-hosts.yml
- group: other
  href: https://artifacts.apis.io/chordio/vendors/chordio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chordio-vendors.yml
- group: build
  href: https://artifacts.apis.io/chordio/packages/chordio-packages.yml
  title: ''
  type: SDKs
  url: packages/chordio-packages.yml
- group: build
  href: https://artifacts.apis.io/chordio/packages/chordio-packages.yml
  title: ''
  type: Packages
  url: packages/chordio-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chordio.com/survey/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chordio.com/survey/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chordio
- group: auth
  href: https://artifacts.apis.io/chordio/security/chordio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chordio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chordio.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.chordio.com/publications
- group: operate
  title: ''
  type: Support
  url: mailto:hello@chordio.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.chordio.com despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.chordio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Chordio provides PX-bench, a long‑horizon benchmark that evaluates how coding agents design product experiences. The platform measures design decisions, UX, accessibility, performance, and functional correctness when adding features to existing products. By offering detailed reports, scorecards, and sample runs, PX‑bench helps developers identify strengths, compare models, and improve agent capabilities over time.
image: https://chordio.com/opengraph-image-pwu6ef?f31a6d4817264100
layout: provider
modified: '2026-12-13'
name: Chordio
nav: Providers
network: true
overview: 'Chordio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benchmarks, Artificial Intelligence, Coding Agents, and Product Experience.


  Chordio''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 13.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Chordio Domain Security
  slug: chordio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chordio
tags:
- Company
- Benchmarks
- Artificial Intelligence
- Coding Agents
- Product Experience
website: https://chordio.com
---
