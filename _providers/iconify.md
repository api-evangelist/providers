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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/iconify/hosts/iconify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iconify-hosts.yml
- group: other
  href: https://artifacts.apis.io/iconify/vendors/iconify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iconify-vendors.yml
- group: build
  href: https://artifacts.apis.io/iconify/packages/iconify-packages.yml
  title: ''
  type: SDKs
  url: packages/iconify-packages.yml
- group: build
  href: https://artifacts.apis.io/iconify/packages/iconify-packages.yml
  title: ''
  type: Packages
  url: packages/iconify-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://iconify.design/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iconify.design/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://iconify.design/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iconify
- group: start
  title: ''
  type: GettingStarted
  url: https://iconify.design/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iconify.design/
- group: auth
  href: https://artifacts.apis.io/iconify/security/iconify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iconify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iconify.design
coverage:
  checked: '2026-11-29'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.iconify.design/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: 'Iconify is a company surfaced via the API Evangelist harvest backlog (source: search-qc) and added to the network as a stub for full-pipeline profiling.'
image: https://iconify.design/assets/og/iconify.png
layout: provider
modified: '2026-11-29'
name: Iconify
nav: Providers
network: true
overview: 'Iconify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Iconify''s developer surface includes support, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 32.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iconify/iconify-2026-12-08T215816.png
security:
- kind: domain-security
  name: Iconify Domain Security
  slug: iconify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iconify
tags:
- Company
website: https://iconify.design
---
