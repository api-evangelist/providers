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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/hpmicro/hosts/hpmicro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hpmicro-hosts.yml
- group: build
  href: https://artifacts.apis.io/hpmicro/packages/hpmicro-packages.yml
  title: ''
  type: Packages
  url: packages/hpmicro-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.hpmicro.com/Cn/Index/search/wd/SDK
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hpmicro.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.hpmicro.com/about-oar/news/company-news
- group: docs
  title: ''
  type: Documentation
  url: https://doc.hpmicro.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hpmicro
- group: auth
  href: https://artifacts.apis.io/hpmicro/security/hpmicro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hpmicro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hpmicro.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hpmicro/hpmicro-ai-tools
coverage:
  checked: '2026-12-03'
  detail: Hpmicro designs semiconductor hardware and does not expose a public software API.
  evidence:
  - status: 200
    url: https://www.hpmicro.com
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: Hpmicro (先楫半导体) is a semiconductor company based in China that designs and manufactures microcontrollers, EtherCAT motion control MCUs, and related industrial and consumer electronics solutions. Their product portfolio includes the HPM5E00 series for EtherCAT applications, HPM6E00 series for servo drives, and a range of microcontroller families targeting automotive, AI, power grid, and IoT markets. The company provides design resources, software development kits, reference designs, and technical support through their website.
layout: provider
modified: '2026-12-03'
name: Hpmicro
nav: Providers
network: true
overview: 'Hpmicro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Microcontroller, Industrial, IoT, and China.


  Hpmicro''s developer surface includes documentation and 9 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hpmicro/hpmicro-2026-12-08T215231.png
security:
- kind: domain-security
  name: Hpmicro Domain Security
  slug: hpmicro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hpmicro
tags:
- Semiconductors
- Microcontroller
- Industrial
- IoT
- China
website: https://www.hpmicro.com
---
