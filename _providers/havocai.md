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
  href: https://artifacts.apis.io/havocai/security/havocai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/havocai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.havocai.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@HavocAI
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/@HavocAI
- group: company
  title: ''
  type: Newsroom
  url: https://havocai.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HavocAI
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/havocai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/havocai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/havocai_usv
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@HavocAI-Solutions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://havocai.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://havocai.com/terms-of-service
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/havocai_stock/
- group: commercial
  href: https://artifacts.apis.io/havocai/terms/havocai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/havocai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/havocai/privacy/havocai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/havocai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/havocai/eligibility/havocai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/havocai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/havocai/data-license/havocai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/havocai-data-license.yml
created: '2026-07-31'
description: HavocAI (Havoc) is a Providence, Rhode Island-based defense technology company building all-domain collaborative autonomy software and autonomous surface vessels for the U.S. Navy, U.S. Army and allied militaries. Its software suite pairs Havoc OS, an edge autonomy operating system for heterogeneous platforms, with Havoc C2 for one-to-many operator control, Havoc Insights for real-time sensor and telemetry analytics, and Havoc Connect, a resilient peer-to-peer overlay network for degraded or GPS-denied environments. The company builds the Rampage, Seahound, Kiakoa and Atlas autonomous surface vessels and is partnered with Hanwha on 200-foot ASVs. Enrichment probing in July 2026 found no public developer API, OpenAPI or other machine-readable contract, no developer portal or documentation, no published SDKs or packages, no MCP server, and no A2A agent card - the platform is delivered under defense contract rather than as a self-serve developer product.
layout: provider
modified: '2026-07-31'
name: HavocAI
nav: Providers
network: true
overview: 'HavocAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Defense Technology, Autonomy, and Robotics.


  HavocAI''s developer surface includes engineering blog, YouTube channel, and 15 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/havocai/havocai-2026-08-07T170005.png
security:
- kind: domain-security
  name: HavocAI Domain Security
  slug: havocai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: havocai
tags:
- Company
- Defense
- Defense Technology
- Autonomy
- Robotics
- Maritime
- Uncrewed Systems
- Artificial Intelligence
- Command and Control
- Aerospace and Defense
website: https://www.havocai.com/
---
