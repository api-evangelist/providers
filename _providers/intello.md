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
- group: auth
  href: https://artifacts.apis.io/intello/security/intello-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intello-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intello/security/intello-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intello-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intello-io
- group: company
  title: ''
  type: Website
  url: https://www.zylo.com
- group: company
  title: ''
  type: Blog
  url: https://zylo.com/blog
created: '2026-03-27'
description: Intello was a SaaS management platform providing SaaS discovery, usage analytics, and spend optimization for IT teams seeking visibility and control over their software portfolio. The product line is now offered by Zylo, an enterprise SaaS spend optimization and AI consumption cost management platform. There is no separate public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intello.png
layout: provider
modified: '2026-04-28'
name: Intello
nav: Providers
network: true
overview: 'Intello is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SaaS Discovery, SaaS Management, Usage Analytics, and Spend Optimization.


  Intello''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 6.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.39
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intello/intello-2026-06-20T183438.png
security:
- kind: domain-security
  name: Intello Domain Security
  slug: intello-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Intello Trust Center
  slug: intello-trust-center
  summary_line: SOC 2, GDPR
slug: intello
tags:
- SaaS Discovery
- SaaS Management
- Usage Analytics
- Spend Optimization
website: https://www.zylo.com
---
