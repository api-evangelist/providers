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
  href: https://artifacts.apis.io/21vianet/security/21vianet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/21vianet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/21vianet/llms/21vianet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/21vianet-llms.txt
- group: agent
  href: https://artifacts.apis.io/21vianet/well-known/21vianet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/21vianet-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.21vianet.com/
- group: company
  title: ''
  type: Website
  url: https://www.vnet.com/en/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.vnet.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://cn.linkedin.com/company/21vianet-group-limited
created: '2026-07-17'
description: 21Vianet (VNET Group, Inc.) is the largest carrier-neutral internet and data center services provider in China, operating more than 50 data centers across over 20 cities with tens of thousands of cabinets and multi-terabit network port capacity. The company delivers hosting, managed hosting, interconnectivity, cloud, and hybrid IT infrastructure services to enterprise customers, and is the exclusive operator of Microsoft Azure, Microsoft 365, Dynamics 365, and Power Platform in mainland China through its Blue Cloud subsidiary. 21Vianet trades on Nasdaq under the ticker VNET. This profile was added to the API Evangelist network as a portfolio lead; 21Vianet does not publish a public first-party developer API program, so most API artifacts are legitimately not applicable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/21vianet.png
layout: provider
modified: '2026-07-17'
name: 21Vianet
nav: Providers
network: true
overview: 21Vianet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Data Center, Cloud, and Hosting.
random_paper: 26
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 21Vianet Domain Security
  slug: 21vianet-domain-security
  summary_line: no transport/DNS hardening detected
slug: 21vianet
tags:
- Company
- Infrastructure
- Data Center
- Cloud
- Hosting
- Colocation
- China
- Managed Service
website: https://www.21vianet.com/
---
