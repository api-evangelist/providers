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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/awayz/hosts/awayz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awayz-hosts.yml
- group: other
  href: https://artifacts.apis.io/awayz/vendors/awayz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awayz-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.awayz.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.awayz.com/docs/internal/cap/local-setup
- group: auth
  href: https://artifacts.apis.io/awayz/security/awayz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awayz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awayz.com
- group: docs
  title: ''
  type: Documentation
  url: https://awayz.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://awayz.com/api
- group: company
  title: ''
  type: Blog
  url: https://awayz.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://awayz.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awayz.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awayz.com/privacy
coverage:
  checked: 2026-09-27
  detail: The developer portal and docs are served as JavaScript shells, preventing machine‑readable extraction.
  evidence:
  - status: 200
    url: https://awayz.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Awayz by Odynn is a mobile application that helps users maximize earnings from spending and travel for free through points and miles. Leveraging the proprietary CardArb™ algorithm, the platform aggregates credit card rewards, airline miles, and hotel points to suggest optimal spending strategies, enabling users to travel at reduced cost or even for free. The service targets frequent travelers and rewards‑focused consumers seeking to automate and optimize their loyalty program benefits.
image: https://awayz.com/twitter-header.png
layout: provider
modified: '2026-09-27'
name: AWAYZ
nav: Providers
network: true
overview: 'AWAYZ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Fintech, Rewards, Mobile App, and Loyalty.


  AWAYZ''s developer surface includes getting-started guide, documentation, API reference, engineering blog, pricing, and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awayz/awayz-2026-10-11T101212.png
security:
- kind: domain-security
  name: AWAYZ Domain Security
  slug: awayz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: awayz
tags:
- Travel
- Fintech
- Rewards
- Mobile App
- Loyalty
website: https://awayz.com
---
