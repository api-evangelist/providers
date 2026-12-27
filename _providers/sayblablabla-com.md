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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sayblablabla-com/plans/sayblablabla-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sayblablabla-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sayblablabla-com/llms/sayblablabla-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sayblablabla-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sayblablabla-com/well-known/sayblablabla-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sayblablabla-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sayblablabla-com/hosts/sayblablabla-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sayblablabla-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sayblablabla-com/vendors/sayblablabla-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sayblablabla-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sayblablabla-com/security/sayblablabla-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sayblablabla-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sayblablabla.com/
- group: company
  title: ''
  type: Blog
  url: https://sayblablabla.com/blog
- group: start
  title: ''
  type: Login
  url: https://sayblablabla.com/dashboard
- group: company
  title: ''
  type: Newsroom
  url: https://sayblablabla.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://sayblablabla.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sayblablabla.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://sayblablabla.com/security
- group: operate
  title: ''
  type: Support
  url: https://sayblablabla.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sayblablabla.com/terms
coverage:
  detail: No public API documentation or machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.sayblablabla.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: blablabla provides a rehearsal app for actors on iOS and Android that lets users import scenes in PDF, DOCX, Fountain, Final Draft, photos or pasted text, select a character, and rehearse lines with AI‑generated voices for the other characters. The app works offline, is free to start, and offers a Pro subscription for additional voiced scenes each month.
image: https://sayblablabla.com/opengraph-image
layout: provider
modified: '2026-11-23'
name: blablabla
nav: Providers
network: true
overview: 'blablabla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Rehearsal, Actors, and iOS.


  blablabla''s developer surface includes engineering blog, pricing, support, and 12 more developer resources.'
plans:
- name: blablabla Plans Pricing
  plan_count: 2
  slug: sayblablabla-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: blablabla Domain Security
  slug: sayblablabla-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sayblablabla-com
tags:
- Company
- Mobile
- Rehearsal
- Actors
- iOS
- Android
website: https://sayblablabla.com/
---
