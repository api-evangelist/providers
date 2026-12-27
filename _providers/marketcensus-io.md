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
  href: https://artifacts.apis.io/marketcensus-io/security/marketcensus-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/marketcensus-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/marketcensus-io/llms/marketcensus-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketcensus-io-llms.txt
- group: other
  href: https://artifacts.apis.io/marketcensus-io/hosts/marketcensus-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketcensus-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketcensus-io/vendors/marketcensus-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketcensus-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketcensus.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketcensus.io/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://marketcensus.io/signin
- group: auth
  href: https://artifacts.apis.io/marketcensus-io/security/marketcensus-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marketcensus-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketcensus-io/security/marketcensus-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketcensus-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketcensus.io/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's API host or documentation pages.
  evidence:
  - status: 404
    url: https://api.marketcensus.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Market Census provides a platform that aggregates and analyzes market data to help businesses make informed decisions. Based in Melbourne, Australia, the service offers tools for market research, competitive analysis, and trend forecasting. Users can create accounts to access premium features, including detailed reports and custom dashboards. The company emphasizes data privacy and compliance, offering clear terms and privacy policies. Market Census aims to simplify market intelligence for startups and enterprises alike.
image: https://marketcensus.io/opengraph-image
layout: provider
modified: '2026-11-17'
name: Market Census
nav: Providers
network: true
overview: Market Census is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Data, Analytics, Business Intelligence, Software-as-a-Service, and Australia.
random_paper: 2
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.6
      score: 19.6
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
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
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Market Census Domain Security
  slug: marketcensus-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Market Census Vulnerability Disclosure
  slug: marketcensus-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: marketcensus-io
tags:
- Market Data
- Analytics
- Business Intelligence
- Software-as-a-Service
- Australia
website: https://marketcensus.io/
---
