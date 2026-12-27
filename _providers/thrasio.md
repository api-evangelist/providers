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
- group: company
  title: ''
  type: Website
  url: https://www.thrasio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.thrasio.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thrasio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thrasio.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.thrasio.com/hc/en-us/p/Privacy-Policy
- group: other
  title: ''
  type: Accessibility
  url: https://www.thrasio.com/accessibility
- group: company
  title: ''
  type: Careers
  url: https://www.thrasio.com/company/careers
- group: company
  title: ''
  type: Partners
  url: https://www.thrasio.com/commercial-opportunities
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thrasio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/thrasio
- group: other
  title: ''
  type: StockProfile
  url: https://forgeglobal.com/thrasio_stock/
- group: auth
  href: https://artifacts.apis.io/thrasio/security/thrasio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrasio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/thrasio/llms/thrasio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thrasio-llms.txt
- group: other
  href: https://artifacts.apis.io/thrasio/privacy/thrasio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thrasio-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Thrasio is an Amazon-marketplace brand aggregator selling physical consumer goods; api./developer./docs.thrasio.com do not resolve at all, and its only public GitHub repos are a CircleCI Helm chart and a forked Ruby gem.
  evidence:
  - status: 404
    url: https://www.thrasio.com/developers
  - status: 404
    url: https://www.thrasio.com/openapi.json
  - status: 404
    url: https://www.thrasio.com/.well-known/agent-card.json
  - status: 404
    url: https://www.thrasio.com/llms.txt
  - status: 0
    url: https://api.thrasio.com/
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Thrasio is a consumer products company founded in 2018 and headquartered in Walpole, Massachusetts, that acquires and operates e-commerce-native consumer brands — principally Amazon marketplace sellers — and then scales them with data science, supply-chain and marketing operations. The company states it is one of Amazon''s top five sellers, that its products reach more than 80 million households, and that it sells across 150+ retailers. Thrasio is a brand aggregator and operator rather than a software vendor: it publishes no developer portal, no public API, no SDKs and no machine-readable specifications, and its own marketplace integrations run over Amazon''s Selling Partner API rather than over any Thrasio-published interface.'
layout: provider
modified: '2026-08-05'
name: Thrasio
nav: Providers
network: true
overview: 'Thrasio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Consumer Goods, Retail, and Marketplace.


  Thrasio''s developer surface includes engineering blog, YouTube channel, and 12 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thrasio/thrasio-2026-09-02T163558.png
security:
- kind: domain-security
  name: Thrasio Domain Security
  slug: thrasio-domain-security
  summary_line: TLSv1.3
slug: thrasio
tags:
- Company
- E-Commerce
- Consumer Goods
- Retail
- Marketplace
- Brands
- Amazon
website: https://www.thrasio.com/
---
