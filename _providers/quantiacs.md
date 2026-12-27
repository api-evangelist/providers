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
- description: API reference for Quantiacs platform providing data and trading functionality.
  name: Quantiacs API
  slug: quantiacs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/quantiacs/hosts/quantiacs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quantiacs-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quantiacs
- group: auth
  href: https://artifacts.apis.io/quantiacs/security/quantiacs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantiacs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantiacs.com
- group: docs
  title: ''
  type: Documentation
  url: https://quantiacs.com/documentation/en/
coverage:
  checked: '2026-12-24'
  detail: Documentation pages return 403 errors and no OpenAPI spec is available.
  evidence:
  - status: 403
    url: https://quantiacs.com/documentation/en/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Quantiacs provides a data-driven platform that connects quantitative traders with institutional capital. The company offers a suite of tools for algorithmic trading, including backtesting, performance analytics, and a marketplace where successful strategies can receive funding. Their services aim to democratize access to financial markets by enabling independent researchers to monetize their models while providing investors with diversified, systematic investment options. Quantiacs focuses on transparency, rigorous risk management, and fostering a community of quantitative innovators.
image: https://quantiacs.com/faviconsQuantiacs/quantiacs-logo.png
layout: provider
modified: '2026-12-20'
name: Quantiacs
nav: Providers
network: true
overview: 'Quantiacs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Trading, Data Analytics, and Algorithmic-Research.


  Quantiacs'' developer surface includes documentation and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 8.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quantiacs Domain Security
  slug: quantiacs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: quantiacs
tags:
- Company
- Finance
- Trading
- Data Analytics
- Algorithmic-Research
website: https://quantiacs.com
---
