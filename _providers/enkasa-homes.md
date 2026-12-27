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
  href: https://artifacts.apis.io/enkasa-homes/hosts/enkasa-homes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enkasa-homes-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enkasahomes.com/privacy/
- group: other
  title: ''
  type: Leadership
  url: https://www.enkasahomes.com/team/
- group: docs
  title: ''
  type: Documentation
  url: https://www.enkasahomes.com/guides/
- group: auth
  href: https://artifacts.apis.io/enkasa-homes/security/enkasa-homes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enkasa-homes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enkasahomes.com
coverage:
  checked: '2026-12-01'
  detail: Enkasa Homes website provides only real estate listings and no developer API.
  evidence:
  - status: 200
    url: https://www.enkasahomes.com
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Enkasa Homes is a real estate brokerage based in the East Bay region, offering residential and commercial property services. The company provides listings, market insights, and client support through its website, focusing on personalized service and community engagement. As a local brokerage, Enkasa Homes connects buyers, sellers, and renters with tailored solutions and expert guidance throughout the transaction process.
image: https://www.enkasahomes.com/wp-content/uploads/2023/11/Enkasa-SocialCard.jpg
layout: provider
modified: '2026-12-01'
name: Enkasa Homes
nav: Providers
network: true
overview: 'Enkasa Homes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Brokerage, East Bay, Residential, and Commercial.


  Enkasa Homes'' developer surface includes documentation and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 20.6
      score: 5.6
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.31
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enkasa Homes Domain Security
  slug: enkasa-homes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enkasa-homes
tags:
- Real Estate
- Brokerage
- East Bay
- Residential
- Commercial
website: https://www.enkasahomes.com
---
