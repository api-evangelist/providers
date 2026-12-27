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
- group: commercial
  href: https://artifacts.apis.io/punchbowl/plans/punchbowl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/punchbowl-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/punchbowl/hosts/punchbowl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/punchbowl-hosts.yml
- group: other
  href: https://artifacts.apis.io/punchbowl/vendors/punchbowl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/punchbowl-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.punchbowl.com/
- group: auth
  href: https://artifacts.apis.io/punchbowl/security/punchbowl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/punchbowl-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.punchbowl.com/upgrade
- group: start
  title: ''
  type: Login
  url: https://www.punchbowl.com/signin
- group: operate
  title: ''
  type: Support
  url: https://help.punchbowl.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.punchbowl.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.punchbowl.com/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/punchbowl
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Punchbowl
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/Punchbowl/
coverage:
  checked: '2026-12-24'
  detail: Punchbowl (Sincere Corporation) publishes a consumer invitations site and a Help Scout help center at help.punchbowl.com whose 218 indexed articles cover accounts, billing and invitations with no API, developer or integration pages, and contract discovery on www.punchbowl.com, help.punchbowl.com and api.punchbowl.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.punchbowl.com/
  - status: 200
    url: https://help.punchbowl.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Punchbowl is an online invitations and ecards service for creating and sending digital invitations for birthdays, baby showers, weddings, holidays and other events, with RSVP tracking, co-hosting, potluck sign-ups, polling and reminders, plus a licensed character collection and mobile apps for iOS and Android. Punchbowl is part of Sincere Corporation, whose family of brands also includes Lovebird, Timehop and Memento. No public developer API, documentation or developer portal is published on punchbowl.com.
image: https://static.punchbowl.com/assets/homepage/facebook_share-32c8d372a3d5bcf30251ca877a2c9071c2d679ac1e4adc7c2f66ce4c77d7a6f1.jpg
layout: provider
modified: '2026-12-24'
name: Punchbowl
nav: Providers
network: true
overview: 'Punchbowl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Online Invitations, E‑cards, RSVP, and Event.


  Punchbowl''s developer surface includes pricing, support, and 11 more developer resources.'
plans:
- name: Punchbowl Plans Pricing
  plan_count: 4
  slug: punchbowl-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Punchbowl Domain Security
  slug: punchbowl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: punchbowl
tags:
- Company
- Online Invitations
- E‑cards
- RSVP
- Event
- Party Planning
- Consumer
website: https://www.punchbowl.com/
---
