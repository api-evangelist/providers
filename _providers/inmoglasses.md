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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/inmoglasses/llms/inmoglasses-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inmoglasses-llms.txt
- group: agent
  href: https://artifacts.apis.io/inmoglasses/well-known/inmoglasses-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inmoglasses-well-known.yml
- group: build
  href: https://artifacts.apis.io/inmoglasses/packages/inmoglasses-packages.yml
  title: ''
  type: SDKs
  url: packages/inmoglasses-packages.yml
- group: build
  href: https://artifacts.apis.io/inmoglasses/packages/inmoglasses-packages.yml
  title: ''
  type: Packages
  url: packages/inmoglasses-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inmo.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inmo.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.inmo.com/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/INMOXR
- group: other
  href: https://artifacts.apis.io/inmoglasses/hosts/inmoglasses-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inmoglasses-hosts.yml
- group: other
  href: https://artifacts.apis.io/inmoglasses/vendors/inmoglasses-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inmoglasses-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inmoglasses/security/inmoglasses-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inmoglasses-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inmoxr.com
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL schema provided; GraphQL endpoint returned error without schema.
  evidence:
  - status: 200
    url: https://www.inmo.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: 'Inmoglasses is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://www.inmo.com/cdn/shop/files/logo-1200x628.jpg?v=1742379320
layout: provider
modified: '2026-12-04'
name: Inmoglasses
nav: Providers
network: true
overview: Inmoglasses is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Glasses, AR Glasses, Real-Time Translation, and Hands‑free Navigation.
random_paper: 29
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.8
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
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
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inmoglasses/inmoglasses-2026-12-08T220617.png
security:
- kind: domain-security
  name: Inmoglasses Domain Security
  slug: inmoglasses-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inmoglasses
tags:
- AI Glasses
- AR Glasses
- Real-Time Translation
- Hands‑free Navigation
website: https://inmoxr.com
---
