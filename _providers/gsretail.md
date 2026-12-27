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
  href: https://artifacts.apis.io/gsretail/hosts/gsretail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gsretail-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gsretail/security/gsretail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gsretail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gsretail.it
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gsretail.it/en/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.gsretail.it/en/cookie/
- group: company
  title: ''
  type: AboutUs
  url: https://www.gsretail.it/en/about-us/
- group: other
  title: ''
  type: Sustainability
  url: https://www.gsretail.it/en/sustainability/
- group: company
  title: ''
  type: News
  url: https://www.gsretail.it/en/news/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.gsretail.it/en/contact-us/
coverage:
  checked: '2026-12-13'
  detail: No public developer documentation or API specification found on gsretail.it.
  evidence:
  - status: 200
    url: https://gsretail.it
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Grandi Stazioni Retail (GSR) operates a network of major railway stations across Italy, offering retail, advertising, leasing and temporary store solutions. It connects brands with high‑traffic transport hubs, providing digital and static advertising spaces, media assets, and comprehensive services for brand activation. GSR emphasizes sustainability, innovation, and a strong presence in 11 cities covering 14 major stations, managing over 1,800 media assets and thousands of square meters of commercial space.
image: http://www.gsretail.it/wp-content/uploads/2019/05/milano-centrale-ristoranti-e-bar-1140x660.jpg
layout: provider
modified: '2026-12-13'
name: Grandi Stazioni Retail
nav: Providers
network: true
overview: 'Grandi Stazioni Retail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Leasing, Temporary Store, Advertising, Event, and Retail Spaces.


  Grandi Stazioni Retail''s developer surface includes product news and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Grandi Stazioni Retail Domain Security
  slug: gsretail-domain-security
  summary_line: TLSv1.2 · DMARC
slug: gsretail
tags:
- Leasing
- Temporary Store
- Advertising
- Event
- Retail Spaces
- Railway stations
- Brand Hub
website: https://gsretail.it
---
