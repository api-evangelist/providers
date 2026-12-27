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
- group: auth
  href: https://artifacts.apis.io/limofind/security/limofind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limofind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limofind.com
- group: company
  title: ''
  type: Blog
  url: https://limofind.com/blog/
- group: agent
  href: https://artifacts.apis.io/limofind/llms/limofind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limofind-llms.txt
created: '2026-07-17'
description: LimoFind is a United States consumer marketplace and quote-request service for ground transportation rentals — limousines, party buses, charter buses, sprinter buses, mini buses and shuttle buses — connecting travelers with local operators near them. The site runs an instant online quote funnel organized by occasion (weddings, proms, airport transfers, corporate travel, bachelor and bachelorette parties, birthdays, concerts and sporting events, funerals, wine tasting tours, nights out) and by vehicle class, backed by a large set of state and city landing pages covering major metropolitan markets across the country. LimoFind is a WordPress-published consumer property with a blog covering rental costs and booking guidance; it publishes no public developer program, API, SDK or documentation surface.
image: https://www.limofind.com/wp-content/uploads/2020/01/banner-image.png
layout: provider
modified: '2026-07-19'
name: LimoFind
nav: Providers
network: true
overview: 'LimoFind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Ground Transportation, Travel, and Marketplace.


  LimoFind''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limofind/limofind-2026-07-25T225208.png
security:
- kind: domain-security
  name: LimoFind Domain Security
  slug: limofind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: limofind
tags:
- Company
- Transportation
- Ground Transportation
- Travel
- Marketplace
- Limousine
- Charter Bus
- Local Services
website: https://limofind.com
---
