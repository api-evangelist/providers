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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Travel planning API for WonderKit
  name: WonderKit API
  slug: wonderkit-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wonderkit-app/plans/wonderkit-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wonderkit-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wonderkit-app/llms/wonderkit-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wonderkit-app-llms.txt
- group: other
  href: https://artifacts.apis.io/wonderkit-app/a2a/wonderkit-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wonderkit-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/wonderkit-app/well-known/wonderkit-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wonderkit-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/wonderkit-app/hosts/wonderkit-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wonderkit-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/wonderkit-app/vendors/wonderkit-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wonderkit-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wonderkit.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wonderkit.app/privacy
- group: auth
  href: https://artifacts.apis.io/wonderkit-app/security/wonderkit-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wonderkit-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wonderkit.app/
- group: docs
  title: ''
  type: Documentation
  url: https://wonderkit.app/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://wonderkit.app/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://wonderkit.app/start?source=landing_nav
- group: operate
  title: ''
  type: Support
  url: https://wonderkit.app/signin
- group: company
  title: ''
  type: Blog
  url: https://wonderkit.app/blog
coverage:
  checked: '2026-11-29'
  detail: WonderKit provides a SaaS travel planning service with no public API surface.
  evidence:
  - status: 200
    url: https://wonderkit.app/
  reason: tenant-only
  state: none
created: '2026-11-28'
description: WonderKit is a collaborative travel planning platform that uses AI to create personalized itineraries for groups. Users can explore destinations, vote on activities, and receive real‑time adjustments. The service offers subscription and pay‑per‑trip pricing, integrates airline fare checks, packing lists, and cost estimates, and supports multi‑user voting to tailor trips for families, friends, or couples.
image: https://wonderkit.app/og-image.png
layout: provider
modified: '2026-11-28'
name: WonderKit
nav: Providers
network: true
overview: 'WonderKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Artificial Intelligence, Collaboration, Group Planning, and Subscription.


  WonderKit''s developer surface includes documentation, pricing, getting-started guide, support, engineering blog, and 10 more developer resources.'
plans:
- name: WonderKit Plans Pricing
  plan_count: 6
  slug: wonderkit-app-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WonderKit Domain Security
  slug: wonderkit-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wonderkit-app
tags:
- Travel
- Artificial Intelligence
- Collaboration
- Group Planning
- Subscription
- Company
website: https://wonderkit.app/
---
