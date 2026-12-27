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
  href: https://artifacts.apis.io/trexenterprises/hosts/trexenterprises-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trexenterprises-hosts.yml
- group: other
  href: https://artifacts.apis.io/trexenterprises/vendors/trexenterprises-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trexenterprises-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trexenterprises.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trexenterprises.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.trexenterprises.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.trexenterprises.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/trexenterprises/security/trexenterprises-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trexenterprises-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trexenterprises.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.trexenterprises.com
  - status: 403
    url: https://equityzen.com/company/trexenterprises
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Trex Enterprise Corporation provides advanced radar and sensor solutions for aviation and defense, including FOD detection, passive millimeter-wave radar, optics and laser radar, and millimeter-wave radar systems. The company offers products such as FOD Finder XF and XM, and serves airports worldwide. It also provides related services, news updates, and career opportunities, reflecting a comprehensive portfolio in aerospace safety and technology.
image: https://www.trexenterprises.com/wp-content/uploads/sites/31/2020/11/FOD_mastlogob-1.gif
layout: provider
modified: '2026-12-23'
name: Trex Enterprise Corporation
nav: Providers
network: true
overview: 'Trex Enterprise Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Radar, Aviation, Defense, and Sensors.


  Trex Enterprise Corporation''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trex Enterprise Corporation Domain Security
  slug: trexenterprises-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trexenterprises
tags:
- Company
- Radar
- Aviation
- Defense
- Sensors
website: https://www.trexenterprises.com
---
