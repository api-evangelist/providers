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
- group: agent
  href: https://artifacts.apis.io/guidesly/llms/guidesly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guidesly-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guidesly.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guidesly.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://guidesly.com/news
- group: company
  title: ''
  type: Blog
  url: https://guidesly.com/fishing/blog
- group: other
  href: https://artifacts.apis.io/guidesly/hosts/guidesly-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/guidesly-hosts.yml
- group: other
  href: https://artifacts.apis.io/guidesly/vendors/guidesly-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/guidesly-vendors.yml
- group: auth
  href: https://artifacts.apis.io/guidesly/security/guidesly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guidesly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guidesly.com
coverage:
  checked: '2026-12-22'
  detail: OpenAPI spec URL https://guidesly.com/openapi.json returned 404 and no docs host is present.
  evidence:
  - status: 404
    url: https://guidesly.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Guidesly is an online platform that connects anglers with fishing guides and charter services across the United States. Users can browse, compare, and book guided fishing trips, ranging from freshwater lakes to deep-sea excursions. The service offers a marketplace for guide operators to list their offerings, manage bookings, and provide detailed trip information. Guidesly also provides a Pro app for guide management and a Plus subscription for enhanced features. While the consumer-facing site enables trip reservations, the company does not currently expose a public developer API or documentation.
image: https://dlsmyzcs6vrg4.cloudfront.net/web/static/images/guideslypro/landing1.png
layout: provider
modified: '2026-12-02'
name: Guidesly
nav: Providers
network: true
overview: 'Guidesly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fishing, Marketplace, Booking, and Outdoors.


  Guidesly''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.8
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/guidesly/guidesly-2026-12-08T213605.png
security:
- kind: domain-security
  name: Guidesly Domain Security
  slug: guidesly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guidesly
tags:
- Company
- Fishing
- Marketplace
- Booking
- Outdoors
website: https://guidesly.com
---
