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
- description: API reference not publicly documented; attempts to fetch OpenAPI spec returned HTML pages, indicating a JavaScript‑rendered or catch‑all site without machine‑readable contracts.
  name: Farmers Fridge API
  slug: farmers-fridge-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/farmersfridge/hosts/farmersfridge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmersfridge-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmersfridge/vendors/farmersfridge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmersfridge-vendors.yml
- group: auth
  href: https://artifacts.apis.io/farmersfridge/security/farmersfridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmersfridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.farmersfridge.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.farmersfridge.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.farmersfridge.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.farmersfridge.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.farmersfridge.com/privacy/
- group: company
  title: ''
  type: Careers
  url: https://www.farmersfridge.com/careers/
- group: company
  title: ''
  type: Press
  url: https://www.farmersfridge.com/press/
coverage:
  checked: '2026-12-01'
  detail: Order subdomain serves HTML pages for OpenAPI endpoints, indicating docs are JavaScript‑rendered and no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://order.farmersfridge.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Farmer’s Fridge operates a network of smart vending machines stocked with fresh, chef‑crafted meals and snacks across the United States. Founded in 2013, the company provides healthy, ready‑to‑eat options in workplaces, airports, hospitals, universities and other public venues. Their mission is to make fruits and vegetables accessible to everyone by delivering balanced meals through convenient refrigerated fridges, supported by a mobile app for ordering and rewards.
image: https://images.ctfassets.net/6icpdjijyrth/1RLJbVTYsl6jHWmKLAFJ4P/3159fbcece8bee2f1fbc3e1cc9585a06/Artboard_1_copy_5.png?w=1920&h=1080&q=75&fm=png
layout: provider
modified: '2026-12-01'
name: Farmer’s Fridge
nav: Providers
network: true
overview: 'Farmer’s Fridge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Ready‑to‑Eat Meals and Smart Fridge.


  Farmer’s Fridge''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Farmer’s Fridge Domain Security
  slug: farmersfridge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: farmersfridge
tags:
- Ready‑to‑Eat Meals
- Smart Fridge
website: https://www.farmersfridge.com
---
