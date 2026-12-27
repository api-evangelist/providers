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
- description: Unified WhatsApp API providing REST endpoints for messaging, chats, groups, and channels.
  name: WaAPI
  slug: waapi
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/waapi-app/plans/waapi-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waapi-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/waapi-app/well-known/waapi-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waapi-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/waapi-app/hosts/waapi-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/waapi-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/waapi-app/vendors/waapi-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/waapi-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://waapi.app/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@waapiapp/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://waapi.app/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://waapi.app/login
- group: company
  title: ''
  type: Blog
  url: https://waapi.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://waapi.readme.io/reference/waapi-api-documentation
- group: auth
  href: https://artifacts.apis.io/waapi-app/security/waapi-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waapi-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waapi.app/
- group: other
  href: https://artifacts.apis.io/waapi-app/privacy/waapi-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/waapi-app-privacy-policy.yml
created: '2026-10-31'
description: WaAPI provides a unified WhatsApp API for developers, enabling sending and receiving messages, managing chats, groups, and channels through a single REST interface. It offers a flat-rate pricing model per connected account with unlimited messages and requires no prior approval, simplifying integration for businesses and developers alike.
image: https://waapi.app/og-image.png
layout: provider
modified: '2026-10-31'
name: waapi-app
nav: Providers
network: true
overview: 'waapi-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, WhatsApp, and Communications.


  waapi-app''s developer surface includes engineering blog, API reference, and 11 more developer resources.'
plans:
- name: waapi-app Plans Pricing
  plan_count: 1
  slug: waapi-app-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: waapi-app Domain Security
  slug: waapi-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waapi-app
tags:
- Company
- Messaging
- WhatsApp
- Communications
website: https://waapi.app/
---
