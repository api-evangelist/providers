---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    event_surface_described: documented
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SendNow provides document sharing and collaboration APIs as described in their developer documentation.
  name: SendNow Live API
  slug: sendnow-live-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sendnow-live/plans/sendnow-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendnow-live-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sendnow-live/llms/sendnow-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendnow-live-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendnow-live/well-known/sendnow-live-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendnow-live-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendnow-live/hosts/sendnow-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendnow-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendnow-live/vendors/sendnow-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendnow-live-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://sendnow.live/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendnow.live/terms
- group: operate
  title: ''
  type: Support
  url: https://sendnow.live/support
- group: auth
  title: ''
  type: Security
  url: https://sendnow.live/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendnow.live/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sendnow.live/pricing
- group: company
  title: ''
  type: Blog
  url: https://sendnow.live/blog
- group: auth
  href: https://artifacts.apis.io/sendnow-live/security/sendnow-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendnow-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendnow.live/
created: '2026-11-24'
description: SendNow provides a secure virtual data room and document sharing platform for fundraising, M&A, and client deals. It offers NDA gates, dynamic watermarks, screenshot protection, real‑time page‑by‑page analytics, custom domains, and AI‑assisted data‑room creation via Claude or ChatGPT. Free 24‑hour trial available, with pricing from $9 to $49 per month.
image: https://sendnow.live/opengraph.png
layout: provider
modified: '2026-11-24'
name: SendNow
nav: Providers
network: true
overview: 'SendNow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Document Sharing, Virtual Data Room, Secure Sharing, Real-Time Analytics, and AI Integration.


  SendNow''s developer surface includes support, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: SendNow Plans Pricing
  plan_count: 7
  slug: sendnow-live-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 20.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.06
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
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SendNow Domain Security
  slug: sendnow-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sendnow-live
tags:
- Document Sharing
- Virtual Data Room
- Secure Sharing
- Real-Time Analytics
- AI Integration
website: https://sendnow.live/
---
