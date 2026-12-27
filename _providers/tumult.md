---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tumult/plans/tumult-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tumult-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tumult/changelog/tumult-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tumult-changelog.yml
- group: other
  href: https://artifacts.apis.io/tumult/hosts/tumult-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tumult-hosts.yml
- group: build
  href: https://artifacts.apis.io/tumult/integrations/tumult-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tumult-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tumult/vendors/tumult-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tumult-vendors.yml
- group: build
  href: https://artifacts.apis.io/tumult/packages/tumult-packages.yml
  title: ''
  type: SDKs
  url: packages/tumult-packages.yml
- group: build
  href: https://artifacts.apis.io/tumult/packages/tumult-packages.yml
  title: ''
  type: Packages
  url: packages/tumult-packages.yml
- group: company
  title: ''
  type: Website
  url: https://tumult.com
- group: docs
  title: ''
  type: Documentation
  url: https://tumult.com/hype/documentation/
- group: operate
  title: ''
  type: Support
  url: https://tumult.com/support/
- group: company
  title: ''
  type: Blog
  url: https://blog.tumult.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tumult
- group: commercial
  title: ''
  type: Pricing
  url: https://tumult.com/store/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tumult.com/hype/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tumult.com/hype/download/all/
- group: company
  title: ''
  type: Newsroom
  url: https://tumult.com/press/
- group: auth
  href: https://artifacts.apis.io/tumult/security/tumult-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tumult-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tumult.com/hype/privacy/
created: '2026-12-24'
description: 'Tumult Inc. is a San Francisco software company, founded by two Apple veterans and backed by Y Combinator, that builds web design apps for macOS: Tumult Hype, an HTML5 animation and interactive content builder (Standard and Professional editions), Tumult Whisk, an HTML and PHP editor with live preview, and Hype Reflect, an iOS app for previewing Hype and Whisk documents. Tumult publishes no HTTP API; its developer surface is the client-side Hype JavaScript API documented in the Hype documentation, Hype export scripts, the open Hype runtime repository and a first-party WordPress plugin for embedding Hype animations.'
image: https://tumult.com/hype/media/HypeApp-512.png
layout: provider
modified: '2026-12-24'
name: Tumult
nav: Providers
network: true
overview: 'Tumult is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Animation, HTML5, Web Design, and macOS.


  Tumult''s developer surface includes changelog, documentation, support, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Tumult Plans Pricing
  plan_count: 5
  slug: tumult-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Tumult Rate Limits
  slug: tumult-rate-limits
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tumult Domain Security
  slug: tumult-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tumult
tags:
- Company
- Animation
- HTML5
- Web Design
- macOS
- Developer Tools
- Creative Tools
website: https://tumult.com
---
