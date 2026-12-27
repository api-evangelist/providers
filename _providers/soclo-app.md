---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: API for Soclo platform, providing access to content creation and marketing tools.
  name: Soclo API
  slug: soclo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/soclo-app/plans/soclo-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soclo-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soclo-app/changelog/soclo-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/soclo-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/soclo-app/llms/soclo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soclo-app-llms.txt
- group: other
  href: https://artifacts.apis.io/soclo-app/hosts/soclo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soclo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/soclo-app/vendors/soclo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soclo-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://soclo.app/support
- group: operate
  title: ''
  type: StatusPage
  url: https://soclo.app/status
- group: auth
  title: ''
  type: Security
  url: https://soclo.app/security
- group: start
  title: ''
  type: GettingStarted
  url: https://soclo.app/guides/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://soclo.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.soclo.app/
- group: auth
  href: https://artifacts.apis.io/soclo-app/security/soclo-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/soclo-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/soclo-app/security/soclo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soclo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soclo.app/
- group: docs
  title: ''
  type: Documentation
  url: https://soclo.app/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://soclo.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soclo.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soclo.app/privacy
created: '2026-11-24'
description: Soclo provides AI-powered content creation and marketing tools for small businesses, creators, and teams. Its platform enables users to generate ads, videos, social media posts, and marketing plans using artificial intelligence, with features like Autopilot scheduling, competitor monitoring, and integrated analytics. Soclo aims to simplify marketing workflows by offering a unified dashboard for planning, creating, and publishing content across multiple channels.
image: https://soclo.app/og-v3.png
layout: provider
modified: '2026-11-24'
name: Soclo
nav: Providers
network: true
overview: 'Soclo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Content, Website Builder, Paid Ads, Small Business Tools, and Creator Tools.


  Soclo''s developer surface includes changelog, support, getting-started guide, engineering blog, documentation, pricing, and 12 more developer resources.'
plans:
- name: Soclo Plans Pricing
  plan_count: 5
  slug: soclo-app-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 28.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Soclo Domain Security
  slug: soclo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Soclo Trust Center
  slug: soclo-app-trust-center
  summary_line: trust center published
slug: soclo-app
tags:
- AI Content
- Website Builder
- Paid Ads
- Small Business Tools
- Creator Tools
website: https://soclo.app/
---
