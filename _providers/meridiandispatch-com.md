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
- description: API for Meridian Dispatch travel planning service, referenced from the site API page.
  name: Meridian Dispatch API
  slug: meridian-dispatch-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/meridiandispatch-com/plans/meridiandispatch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meridiandispatch-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/meridiandispatch-com/llms/meridiandispatch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meridiandispatch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/meridiandispatch-com/well-known/meridiandispatch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meridiandispatch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/meridiandispatch-com/hosts/meridiandispatch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meridiandispatch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/meridiandispatch-com/vendors/meridiandispatch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meridiandispatch-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.meridiandispatch.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meridiandispatch.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.meridiandispatch.com/login
- group: auth
  href: https://artifacts.apis.io/meridiandispatch-com/security/meridiandispatch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meridiandispatch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meridiandispatch.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meridiandispatch.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meridiandispatch.com/terms
created: '2026-11-18'
description: Meridian Dispatch is a travel planning and journaling app that lets frequent international travelers plan trips with AI assistance, explore destinations, map daily itineraries, and keep a private photo‑rich travel journal. The service is free to start, integrates with AI models like Claude, ChatGPT, and Grok via its MCP connector, and offers a mobile app available on the App Store.
image: https://www.meridiandispatch.com/og-home.jpg
layout: provider
modified: '2026-11-18'
name: Meridian Dispatch
nav: Providers
network: true
overview: 'Meridian Dispatch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Artificial Intelligence, Journaling, Mobile App, and Trip Planning.


  Meridian Dispatch''s developer surface includes support, pricing, and 10 more developer resources.'
plans:
- name: Meridian Dispatch Plans Pricing
  plan_count: 2
  slug: meridiandispatch-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/meridiandispatch-com/meridiandispatch-com-2026-12-08T230812.png
security:
- kind: domain-security
  name: Meridian Dispatch Domain Security
  slug: meridiandispatch-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meridiandispatch-com
tags:
- Travel
- Artificial Intelligence
- Journaling
- Mobile App
- Trip Planning
website: https://meridiandispatch.com/
---
