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
api_count: 1
apis:
- description: API for True Essence Foods, as described on the Technology page.
  name: True Essence Foods API
  slug: true-essence-foods-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/trueessencefoods/hosts/trueessencefoods-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trueessencefoods-hosts.yml
- group: other
  href: https://artifacts.apis.io/trueessencefoods/vendors/trueessencefoods-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trueessencefoods-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trueessencefoods/security/trueessencefoods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trueessencefoods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trueessencefoods.com
- group: docs
  title: ''
  type: Documentation
  url: https://trueessencefoods.com/technology
- group: company
  title: ''
  type: AboutUs
  url: https://trueessencefoods.com/about-us
- group: operate
  title: ''
  type: ContactUs
  url: https://trueessencefoods.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trueessencefoods.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://trueessencefoods.com/cookie-policy
- group: company
  title: ''
  type: Newsroom
  url: https://trueessencefoods.com/newsroom
- group: other
  title: ''
  type: Industries
  url: https://trueessencefoods.com/industries
coverage:
  checked: '2026-12-23'
  detail: The provider's documentation page does not expose any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://trueessencefoods.com/technology
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: True Essence Foods provides industrial‑scale technology solutions that protect flavor and enhance sustainability for food and beverage producers. Its proprietary mechanical processes, such as Flavor Balancing™ and Flavor Symmetry™ drying, are applied to products including spirits, wine, beer, kombucha, cannabis, chocolate, fruits, vegetables, herbs, spices, and juice concentrates, without additives, preservatives, heat, or high pressure. The company works with manufacturers to preserve taste, aroma, and nutritional value while reducing fresh food waste.
image: https://cdn.prod.website-files.com/62428ed5fb89ab8a0e7cb59e/6296f5e243729f335fa8744e_Homepage%20%E2%80%93%201.jpg
layout: provider
modified: '2026-12-23'
name: Trueessencefoods
nav: Providers
network: true
overview: 'Trueessencefoods is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Flavor Technology, Food Sustainability, Beverage Production, and Food Waste Reduction.


  Trueessencefoods'' developer surface includes documentation and 10 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trueessencefoods Domain Security
  slug: trueessencefoods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trueessencefoods
tags:
- Flavor Technology
- Food Sustainability
- Beverage Production
- Food Waste Reduction
website: https://trueessencefoods.com
---
