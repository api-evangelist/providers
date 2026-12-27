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
  href: https://artifacts.apis.io/foodcourt/hosts/foodcourt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/foodcourt-hosts.yml
- group: auth
  href: https://artifacts.apis.io/foodcourt/security/foodcourt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodcourt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getfoodcourt.com
- group: company
  title: ''
  type: Blog
  url: https://www.getfoodcourt.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getfoodcourt.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getfoodcourt.com/terms-and-conditions
coverage:
  detail: Homepage renders a JavaScript shell with no machine-readable API spec
  evidence:
  - status: 200
    url: https://www.getfoodcourt.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: FoodCourt is a technology platform that connects diners with local restaurants, offering a seamless ordering experience through its mobile app and web interface. The company focuses on providing real-time menu updates, personalized recommendations, and integrated payment solutions, aiming to enhance the overall dining experience for both consumers and restaurant partners. Backed by Y Combinator, FoodCourt continues to expand its services across multiple regions, emphasizing reliability, security, and user-friendly design.
layout: provider
modified: '2026-12-16'
name: FoodCourt
nav: Providers
network: true
overview: 'FoodCourt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Ordering, Mobile App, and Restaurant.


  FoodCourt''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.7
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 0.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FoodCourt Domain Security
  slug: foodcourt-domain-security
  summary_line: TLSv1.3 · HSTS
slug: foodcourt
tags:
- Company
- Food Tech
- Ordering
- Mobile App
- Restaurant
website: https://www.getfoodcourt.com
---
