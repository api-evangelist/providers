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
- group: auth
  href: https://artifacts.apis.io/compass/security/compass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/compass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/compass/security/compass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compass-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urbancompass
- group: company
  title: ''
  type: Website
  url: https://www.compass.com
- group: other
  title: ''
  type: Customers
  url: https://www.compass.com/agents/
- group: other
  title: ''
  type: Resources
  url: https://www.compass.com/concierge/
- group: company
  title: ''
  type: Blog
  url: https://www.compass.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compass.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compass.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/compass-inc-
- group: company
  title: ''
  type: Blog
  url: https://www.compass.com/newsroom/
- group: other
  href: https://artifacts.apis.io/compass/privacy/compass-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compass-privacy-policy.yml
created: '2026-05-04'
description: Compass is a leading real estate technology company headquartered in New York City that provides a tech-enabled brokerage platform connecting agents, buyers, and sellers across the United States. The company combines residential real estate services with proprietary software for agents, including marketing, client management, and listing tools. Compass does not currently publish a public developer API portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/compass.png
layout: provider
modified: '2026-05-04'
name: Compass
nav: Providers
network: true
overview: 'Compass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Brokerage, PropTech, and Fortune 500.


  Compass'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 20.6
      score: 16.1
      weight: 0.15
    base: 8.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 19.0
    catalog_earned_first_party: 0.0
    catalog_gap: 96.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/compass/compass-2026-10-11T184517.png
security:
- kind: domain-security
  name: Compass Domain Security
  slug: compass-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Compass Vulnerability Disclosure
  slug: compass-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: compass
tags:
- Real Estate
- Brokerage
- PropTech
- Fortune 500
website: https://www.compass.com
---
