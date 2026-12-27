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
  href: https://artifacts.apis.io/stanmore-resources/hosts/stanmore-resources-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stanmore-resources-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stanmore-resources/security/stanmore-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stanmore-resources-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stanmore.au/
- group: operate
  title: ''
  type: Support
  url: https://stanmore.au/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stanmore.au/download/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://careers.stanmore.au/
- group: company
  title: ''
  type: Investors
  url: https://stanmore.au/investors/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stanmore-resources-limited/
created: '2026-10-22'
description: 'Stanmore Resources Limited (ASX: SMR) is an Australian mining company with operations and exploration projects in Queensland''s Bowen Basin, and one of Australia''s largest suppliers of metallurgical coal to global markets, primarily for steel making. Its three producing assets are South Walker Creek, Poitrel and the Isaac Plains Complex, with a combined capacity of roughly 14 million tonnes a year, plus development projects at Eagle Downs, Lancewood and the Isaac Downs Extension. The company publishes no public API or developer portal on its website.'
image: https://stanmore.au/wp-content/uploads/2025/08/Stanmore_Logo_Reversed.png
layout: provider
modified: '2026-10-22'
name: Stanmore Resources
nav: Providers
network: true
overview: 'Stanmore Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Metallurgical Coal, Australia, and Natural Resources.


  Stanmore Resources'' developer surface includes support and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.25
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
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
screenshot: https://apis.io/screenshots/stanmore-resources/stanmore-resources-2026-11-03T143733.png
security:
- kind: domain-security
  name: Stanmore Resources Domain Security
  slug: stanmore-resources-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stanmore-resources
tags:
- Company
- Mining
- Metallurgical Coal
- Australia
- Natural Resources
- ASX Listed
website: https://stanmore.au/
---
