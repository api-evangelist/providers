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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for SVT content (not publicly documented)
  name: SVT API
  slug: svt-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/svt-se/security/svt-se-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/svt-se-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/svt-se/well-known/svt-se-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/svt-se-security.txt
- group: auth
  href: https://artifacts.apis.io/svt-se/well-known/svt-se-omoss-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/svt-se-omoss-security.txt
- group: agent
  href: https://artifacts.apis.io/svt-se/well-known/svt-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svt-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/svt-se/hosts/svt-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svt-se-hosts.yml
- group: build
  href: https://artifacts.apis.io/svt-se/packages/svt-se-packages.yml
  title: ''
  type: SDKs
  url: packages/svt-se-packages.yml
- group: build
  href: https://artifacts.apis.io/svt-se/packages/svt-se-packages.yml
  title: ''
  type: Packages
  url: packages/svt-se-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/svt
- group: auth
  href: https://artifacts.apis.io/svt-se/security/svt-se-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/svt-se-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/svt-se/security/svt-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svt-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svt.se/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://svt.se/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: Sveriges Television (SVT) is Sweden's public service television company, providing news, sports, culture, and entertainment across multiple channels and digital platforms. The organization operates a comprehensive online presence at svt.se, offering up-to-date news articles, video streaming, regional coverage, and specialized sections such as SVT Play and SVT Barn. As a major media outlet, SVT delivers content in Swedish and serves a broad audience with a commitment to public service broadcasting.
image: https://www.svtstatic.se/image-news/1200/1.91:1/0.5/0.5/2f93ba843f7e400a13c86112e65490896499522866cbeab7a04aa887efed39b6
layout: provider
modified: '2026-10-15'
name: SVT
nav: Providers
network: true
overview: SVT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Public Service, Television, Sweden, and News.
random_paper: 10
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/svt-se/svt-se-2026-11-03T144132.png
security:
- kind: domain-security
  name: SVT Domain Security
  slug: svt-se-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SVT Vulnerability Disclosure
  slug: svt-se-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: svt-se
tags:
- Media
- Public Service
- Television
- Sweden
- News
website: https://svt.se/
---
