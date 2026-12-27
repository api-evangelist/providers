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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.hungryhub.com/feed/
- group: company
  title: ''
  type: Website
  url: https://web.hungryhub.com
- group: company
  title: ''
  type: Blog
  url: https://blog.hungryhub.com/
- group: operate
  title: ''
  type: Support
  url: https://hungryhub.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hungryhub.zendesk.com/hc/en-us/articles/360009040074
- group: agent
  href: https://artifacts.apis.io/hungryhub/llms/hungryhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hungryhub-llms.txt
- group: auth
  href: https://artifacts.apis.io/hungryhub/security/hungryhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hungryhub-domain-security.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://web.hungryhub.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: HungryHub is a restaurant reservation and dining-deals platform operating primarily in Bangkok, Thailand. It connects diners with fixed-price dining packages — all-you-can-eat buffets, omakase, fine dining, rooftop venues, hotel staycations and cruise dining — from luxury hotels and restaurants, often at significant savings. The consumer marketplace runs on the web and in mobile apps, while a separate business portal gives 2,000+ partner restaurants and hotel chains a booking and package-management dashboard. The company reports serving more than four million customers monthly and is a portfolio company of 500 Global. HungryHub publishes no public developer or partner API; this profile captures its public web, discovery and security surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hungryhub.png
layout: provider
modified: '2026-10-06'
name: HungryHub
nav: Providers
network: true
overview: 'HungryHub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Reservations, Dining, and Hospitality.


  HungryHub''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 8.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hungryhub/hungryhub-2026-07-25T221748.png
security:
- kind: domain-security
  name: HungryHub Domain Security
  slug: hungryhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hungryhub
tags:
- Company
- Restaurant
- Reservations
- Dining
- Hospitality
- Marketplace
- Food and Beverage
- Thailand
website: https://web.hungryhub.com
---
