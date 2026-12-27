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
- description: LaunchKit provides content and guides for creators but does not expose a public API.
  name: LaunchKit API
  slug: launchkit-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/launchkit-io/hosts/launchkit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/launchkit-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchkit-io/vendors/launchkit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/launchkit-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LaunchKit
- group: auth
  href: https://artifacts.apis.io/launchkit-io/security/launchkit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchkit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchkit.io
- group: company
  title: ''
  type: About
  url: https://launchkit.io/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchkit.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchkit.io/terms-of-service/
created: '2026-12-20'
description: Launch Kit is a media‑focused platform that provides creators with guides, how‑tos, and tools to help them monetize and grow their streaming, podcasting, and other online content. The site offers articles on streaming, monetization, tools, and marketing, aiming to empower creators to unleash their full potential.
layout: provider
modified: '2026-12-20'
name: LaunchKit *
nav: Providers
network: true
overview: LaunchKit * is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Creators, Streaming, and Monetization.
random_paper: 24
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LaunchKit * Domain Security
  slug: launchkit-io-domain-security
  summary_line: TLSv1.3
slug: launchkit-io
tags:
- Company
- Media
- Creators
- Streaming
- Monetization
website: https://launchkit.io
---
