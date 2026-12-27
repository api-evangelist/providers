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
  href: https://artifacts.apis.io/nzxt/hosts/nzxt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nzxt-hosts.yml
- group: other
  href: https://artifacts.apis.io/nzxt/vendors/nzxt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nzxt-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nzxt.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.nzxt.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nzxt.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://nzxt.com/blogs/news/tagged/press-releases
- group: start
  title: ''
  type: Login
  url: https://flex.nzxt.com/portal/login
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.nzxt.com/docs/setup
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nzxt.com/
- group: auth
  href: https://artifacts.apis.io/nzxt/security/nzxt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nzxt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nzxt.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.nzxt.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: NZXT designs and manufactures gaming PCs, components, and accessories. The company offers pre‑built gaming computers, custom‑build services, PC cases, cooling solutions, fans, power supplies, and the FLEX subscription for hardware upgrades. It also provides a community hub for gamers and PC enthusiasts, featuring guides, support, and a marketplace for gaming gear.
image: https://nzxt.com/media/fa4fe2bdcc26b1891680f0098c7a3025fdb4c71dc8117e39b78d2b392651e99c
layout: provider
modified: '2026-12-17'
name: NZXT
nav: Providers
network: true
overview: 'NZXT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming PCs, PC Components, PC Rentals, Software, and Community.


  NZXT''s developer surface includes support, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NZXT Domain Security
  slug: nzxt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nzxt
tags:
- Gaming PCs
- PC Components
- PC Rentals
- Software
- Community
website: https://nzxt.com
---
