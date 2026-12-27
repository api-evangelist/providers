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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/deskimo/llms/deskimo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deskimo-llms.txt
- group: agent
  href: https://artifacts.apis.io/deskimo/well-known/deskimo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deskimo-well-known.yml
- group: other
  href: https://artifacts.apis.io/deskimo/hosts/deskimo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deskimo-hosts.yml
- group: other
  href: https://artifacts.apis.io/deskimo/vendors/deskimo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deskimo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/deskimo/security/deskimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deskimo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deskimo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.deskimo.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deskimo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deskimo.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://bo.deskimo.com/create-account-option
- group: start
  title: ''
  type: Login
  url: https://admin.deskimo.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deskimoapp/
created: '2026-12-15'
description: Deskimo (Deskimo Pte. Ltd.) is a Y Combinator-backed flexible workspace booking platform that lets people find and book coworking spaces, day passes and meeting rooms across Europe, the Middle East, Asia and Australia, check in with a QR code and pay per minute for the time they use, with no subscription. It offers web and mobile (iOS and Android) apps, team workspace access and workplace management for businesses, and a channel for workspace operators to list and monetize their space.
image: https://production-deskimo-wordpress.s3.ap-southeast-1.amazonaws.com/wp-content/uploads/2024/08/03043338/one_marina_boulevard-croped.png
layout: provider
mcp_servers:
- description: WordPress MCP server exposing tools for content, WooCommerce, page builders, SEO, and site operations (server card text).
  name: Royal MCP
  slug: royal-mcp
modified: '2026-12-15'
name: Deskimo
nav: Providers
network: true
overview: 'Deskimo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Co-Working, Flexible Workspace, Meeting Rooms, and Workspace Booking.


  Deskimo''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: Deskimo Plans Pricing
  plan_count: 0
  slug: deskimo-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Deskimo Rate Limits
  slug: deskimo-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 11.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.2
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deskimo Domain Security
  slug: deskimo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deskimo
tags:
- Company
- Co-Working
- Flexible Workspace
- Meeting Rooms
- Workspace Booking
- Day Passes
- Workplace Management
- Y Combinator
website: https://www.deskimo.com/
---
