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
- description: KrabiClaw API documented at https://krabiclaw.com/docs
  name: KrabiClaw API
  slug: api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/krabiclaw-com/plans/krabiclaw-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krabiclaw-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/krabiclaw-com/llms/krabiclaw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/krabiclaw-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/krabiclaw-com/well-known/krabiclaw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krabiclaw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/krabiclaw-com/hosts/krabiclaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krabiclaw-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/krabiclaw-com/vendors/krabiclaw-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/krabiclaw-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/krabiclaw-com/security/krabiclaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krabiclaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://krabiclaw.com/
- group: docs
  title: ''
  type: Documentation
  url: https://krabiclaw.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://krabiclaw.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://krabiclaw.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://krabiclaw.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://krabiclaw.com/policies/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://krabiclaw.com/policies/terms
- group: start
  title: ''
  type: SignUp
  url: https://krabiclaw.com/signup
- group: start
  title: ''
  type: Login
  url: https://krabiclaw.com/login
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://api.krabiclaw.com/api/mcp
  - status: 401
    url: https://krabiclaw.com/api/mcp
  - status: 200
    url: https://krabiclaw.com/
  reason: partner-login
  state: gated
created: '2026-11-14'
description: KrabiClaw provides an open-source platform for creating and managing websites, bookings, and payments for restaurants, experiences, lodging, and law firms. The service offers AI-driven content updates via ChatGPT, Claude, and MCP clients, allowing users to modify menus, practice areas, pricing, and media. It includes a beta pricing model with limited spots and integrates with various AI assistants to automate website management and improve online visibility.
image: https://imagedelivery.net/Frxyb2_d_vGyiaXhS5xqCg/media-0041f998-3cc0-438f-b7ac-8f855844e8c1/public
layout: provider
modified: '2026-11-14'
name: KrabiClaw
nav: Providers
network: true
overview: 'KrabiClaw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Websites, Booking, and Payments.


  KrabiClaw''s developer surface includes documentation, pricing, engineering blog, signup flow, and 11 more developer resources.'
plans:
- name: KrabiClaw Plans Pricing
  plan_count: 3
  slug: krabiclaw-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 21.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.08
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/krabiclaw-com/krabiclaw-com-2026-12-08T223433.png
security:
- kind: domain-security
  name: KrabiClaw Domain Security
  slug: krabiclaw-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: krabiclaw-com
tags:
- Company
- Open Source
- Websites
- Booking
- Payments
website: https://krabiclaw.com/
---
