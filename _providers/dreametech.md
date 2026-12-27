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
    agentic_commerce: platform
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dreametech/llms/dreametech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreametech-llms.txt
- group: agent
  href: https://artifacts.apis.io/dreametech/well-known/dreametech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dreametech-well-known.yml
- group: other
  href: https://artifacts.apis.io/dreametech/hosts/dreametech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dreametech-hosts.yml
- group: other
  href: https://artifacts.apis.io/dreametech/vendors/dreametech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dreametech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dreametech.com/pages/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.dreametech.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dreametech.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.dreametech.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://www.dreametech.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/dreametech/security/dreametech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreametech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dreametech.com
coverage:
  checked: '2026-12-13'
  detail: API reference pages return 404 and no machine‑readable specification is available.
  evidence:
  - status: 404
    url: https://www.dreametech.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Dreametech (brand Dreame) designs and sells robot vacuums, smart home cleaning devices, and a range of household appliances including air purifiers, cordless stick vacuums, wet‑dry vacuums, and robot lawn mowers. The company operates a global e‑commerce platform with localized sites for the US, Europe, and Asia, offering membership benefits, support forums, and a retail network of physical stores. Their product line emphasizes AI‑driven navigation, powerful suction, and multi‑surface cleaning, targeting both residential and commercial customers.
image: http://www.dreametech.com/cdn/shop/files/dreame_9352677d-c589-415d-b6d1-283303a9498f_1200x1200.png?v=1630573675
layout: provider
modified: '2026-12-13'
name: Dreametech
nav: Providers
network: true
overview: 'Dreametech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Home Appliances, Smart Home, and E-Commerce.


  Dreametech''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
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
  name: Dreametech Domain Security
  slug: dreametech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dreametech
tags:
- Company
- Robotics
- Home Appliances
- Smart Home
- E-Commerce
website: https://dreametech.com
---
