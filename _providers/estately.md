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
  href: https://artifacts.apis.io/estately/security/estately-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estately-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.estately.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/estately
- group: build
  href: https://artifacts.apis.io/estately/packages/estately-packages.yml
  title: ''
  type: Packages
  url: packages/estately-packages.yml
- group: build
  href: https://artifacts.apis.io/estately/packages/estately-packages.yml
  title: ''
  type: SDKs
  url: packages/estately-packages.yml
- group: agent
  href: https://artifacts.apis.io/estately/llms/estately-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estately-llms.txt
created: '2026-07-17'
description: Estately is a Seattle-based, MLS-based residential real estate search platform for browsing homes for sale, recently sold homes, home values, and neighborhood information, and for connecting buyers and sellers with agents. Estately does not publish a public developer API or developer portal; its notable developer-facing surface is the open-source `rets` Ruby library it maintains for fetching data from RETS (Real Estate Transaction Standard) servers, distributed on RubyGems with a bundled command-line client. This profile was surfaced from VC-portfolio signals (500 Global, Uncork Capital) and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/estately.png
layout: provider
modified: '2026-07-19'
name: Estately
nav: Providers
network: true
overview: Estately is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Homes for Sale, MLS, and Property Search.
random_paper: 35
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/estately/estately-2026-10-11T185212.png
security:
- kind: domain-security
  name: Estately Domain Security
  slug: estately-domain-security
  summary_line: TLSv1.3 · DMARC
slug: estately
tags:
- Company
- Real Estate
- Homes for Sale
- MLS
- Property Search
- RETS
- Open Source
website: https://www.estately.com
---
