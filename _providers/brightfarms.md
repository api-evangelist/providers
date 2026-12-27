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
  href: https://artifacts.apis.io/brightfarms/hosts/brightfarms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brightfarms-hosts.yml
- group: other
  href: https://artifacts.apis.io/brightfarms/vendors/brightfarms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brightfarms-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brightfarms/security/brightfarms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightfarms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightfarms.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.brightfarms.com/about-us/
- group: other
  title: ''
  type: Farms
  url: https://www.brightfarms.com/farms/
- group: other
  title: ''
  type: Products
  url: https://www.brightfarms.com/products/
- group: other
  title: ''
  type: StoreLocator
  url: https://www.brightfarms.com/storelocator/
- group: learn
  title: ''
  type: Recipes
  url: https://www.brightfarms.com/salad-recipes/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightfarms.com/privacy-policy/
- group: company
  title: ''
  type: Press
  url: https://www.brightfarms.com/press/
- group: operate
  title: ''
  type: Contact
  url: https://www.brightfarms.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.brightfarms.com/faq/
- group: other
  href: https://artifacts.apis.io/brightfarms/privacy/brightfarms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightfarms-privacy-policy.yml
coverage:
  checked: '2026-10-06'
  detail: BrightFarms website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.brightfarms.com
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: BrightFarms grows fresh, pesticide‑free greens in indoor farms across the United States, delivering crisp lettuce and salads directly to grocery stores within a day of harvest. The company emphasizes sustainable agriculture, using less water and land while eliminating pesticides, herbicides, and fungicides. Their mission is to create a new generation of farming that benefits the planet and consumers, offering year‑round produce regardless of weather or season.
image: https://www.brightfarms.com/wp-content/uploads/2024/06/Image-Still.jpg
layout: provider
modified: '2026-10-06'
name: BrightFarms
nav: Providers
network: true
overview: 'BrightFarms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Sustainability, Fresh Produce, and Indoor Farming.


  BrightFarms'' developer surface includes FAQ and 13 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightfarms/brightfarms-2026-11-03T122622.png
security:
- kind: domain-security
  name: BrightFarms Domain Security
  slug: brightfarms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightfarms
tags:
- Company
- Agriculture
- Sustainability
- Fresh Produce
- Indoor Farming
website: https://www.brightfarms.com
---
