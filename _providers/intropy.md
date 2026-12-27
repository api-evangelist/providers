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
api_count: 1
apis:
- description: Intropy AI-driven engine API for parts distribution
  name: Intropy API
  slug: intropy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/intropy/hosts/intropy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intropy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intropy.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intropy.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.intropy.ai/news
- group: docs
  title: ''
  type: Documentation
  url: https://dev.intropy.ai/
- group: auth
  href: https://artifacts.apis.io/intropy/security/intropy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intropy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intropy.ai/
created: '2026-12-17'
description: Intropy provides an AI-driven engine for parts distribution, automating inventory and pricing decisions at scale across distribution networks. By leveraging advanced machine learning, Intropy helps distributors increase profitability, optimize stock levels, and streamline pricing strategies, delivering actionable insights and operational efficiency for the parts industry.
image: https://intropy.ai/webclip.png
layout: provider
modified: '2026-12-17'
name: Intropy
nav: Providers
network: true
overview: 'Intropy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Parts Distribution, Inventory, Pricing Optimization, and Machine Learning.


  Intropy''s developer surface includes documentation and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 11.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Intropy Domain Security
  slug: intropy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: intropy
tags:
- Artificial Intelligence
- Parts Distribution
- Inventory
- Pricing Optimization
- Machine Learning
website: https://www.intropy.ai/
---
