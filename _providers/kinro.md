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
  href: https://artifacts.apis.io/kinro/security/kinro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kinro.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kinro.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kinro.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/kinro/privacy/kinro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kinro-privacy-policy.yml
created: '2026-07-17'
description: Kinro is an AI-powered commercial insurance brokerage for small businesses, founded in the Y Combinator Spring 2026 batch and based in San Francisco. Its autonomous AI agents run the full broker workflow around the clock, from prospect identification and quote preparation through comparison, binding, and ongoing certificate and renewal servicing. Kinro targets the roughly 77% of the 36 million U.S. small businesses that are underinsured because traditional brokers cannot profitably serve low-premium accounts. It is licensed across 30 states, appointed by 15+ carriers with access to 50+ markets, and offers general liability, business owner's policies, workers' compensation, commercial auto and trucking, professional liability, cyber, and more. Kinro was surfaced as a Y Combinator portfolio company and enriched in the API Evangelist network; it currently publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kinro.png
layout: provider
modified: '2026-07-19'
name: Kinro
nav: Providers
network: true
overview: 'Kinro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Artificial Intelligence, and Small Business.


  Kinro''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.74
      facet: regulatory
      mean: 16.6
      score: 5.0
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kinro/kinro-2026-07-25T223834.png
security:
- kind: domain-security
  name: Kinro Domain Security
  slug: kinro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kinro
tags:
- Company
- Insurance
- Insurtech
- Artificial Intelligence
- Small Business
- Commercial Insurance
- Brokerage
- Automation
- Y Combinator
website: https://www.kinro.com/
---
