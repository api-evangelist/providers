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
  href: https://artifacts.apis.io/propertyscout/llms/propertyscout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propertyscout-llms.txt
- group: other
  href: https://artifacts.apis.io/propertyscout/hosts/propertyscout-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/propertyscout-hosts.yml
- group: build
  href: https://artifacts.apis.io/propertyscout/integrations/propertyscout-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/propertyscout-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/propertyscout/vendors/propertyscout-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/propertyscout-vendors.yml
- group: auth
  href: https://artifacts.apis.io/propertyscout/security/propertyscout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propertyscout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propertyscout.co.th/
- group: company
  title: ''
  type: Blog
  url: https://propertyscout.co.th/en/insights/
- group: operate
  title: ''
  type: Support
  url: https://propertyscout.co.th/en/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propertyscout.co.th/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propertyscout.co.th/en/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/propertyscout
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://propertyscout.co.th/en/privacy/
coverage:
  checked: '2026-12-23'
  detail: propertyscout.co.th is a Next.js listings marketplace and brokerage whose rendered pages, llms.txt (a listings index), footer and sitemap name no developer portal, API docs, feed or partner API, and its github.com/propertyscout org has no public repositories.
  evidence:
  - status: 200
    url: https://propertyscout.co.th/en/
  - status: 200
    url: https://propertyscout.co.th/llms.txt
  - status: 200
    url: https://api.github.com/orgs/propertyscout/repos
  - status: 200
    url: https://propertyscout.co.th/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: PropertyScout is a Thai property platform that combines a listings marketplace with a managed brokerage for buying, selling and renting condos, houses, villas and land across Bangkok, Phuket, Pattaya, Hua Hin, Koh Samui and Chiang Mai, plus property management, a co-broker programme, project guides and market insights. It is operated by Property Scout Marketplace (Thailand) Co., Ltd. and PropertyScout Brokerage (Thailand) Co., Ltd. in Bangkok, and runs an international listings site as part of the Global Property Network. It publishes no public developer API; its web app calls private same-origin endpoints only.
layout: provider
modified: '2026-12-23'
name: PropertyScout
nav: Providers
network: true
overview: 'PropertyScout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Listings, PropTech, and Brokerage.


  PropertyScout''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 20.6
      score: 13.7
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PropertyScout Domain Security
  slug: propertyscout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: propertyscout
tags:
- Company
- Real Estate
- Property Listings
- PropTech
- Brokerage
- Marketplace
- Rentals
- Thailand
website: https://propertyscout.co.th/
---
