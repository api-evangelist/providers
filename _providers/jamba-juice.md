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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.jamba.com/newsroom
- group: auth
  href: https://artifacts.apis.io/jamba-juice/security/jamba-juice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jamba-juice-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://focusbrands.onspring.com/Survey/c8f3c589-0151-4e3c-bc73-4f1089ab2928
- group: auth
  href: https://artifacts.apis.io/jamba-juice/security/jamba-juice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jamba-juice-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jamba.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.jamba.com
- group: other
  href: https://artifacts.apis.io/jamba-juice/privacy/jamba-juice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jamba-juice-privacy-policy.yml
created: '2026-07-17'
description: Jamba (formerly Jamba Juice) is an American quick-service restaurant chain that blends fruit-and-vegetable smoothies, fresh juices, bowls, and boosts. Founded in 1990 in San Luis Obispo, California, it operates hundreds of locations and is owned by GoTo Foods (formerly Focus Brands). The brand runs a consumer website, mobile ordering apps, and a rewards program; it publishes no public developer API. Surfaced in the API Evangelist network as a trinity-ventures portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jamba-juice.png
layout: provider
modified: '2026-10-06'
name: Jamba Juice
nav: Providers
network: true
overview: 'Jamba Juice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food and Beverage, Restaurant, and Quick Service.


  Jamba Juice''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.53
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jamba-juice/jamba-juice-2026-07-25T223049.png
security:
- kind: domain-security
  name: Jamba Juice Domain Security
  slug: jamba-juice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jamba Juice Vulnerability Disclosure
  slug: jamba-juice-vulnerability-disclosure
  summary_line: disclosure policy published
slug: jamba-juice
tags:
- Company
- Consumer
- Food and Beverage
- Restaurant
- Quick Service
- Smoothies
- Juice
website: https://www.jamba.com
---
