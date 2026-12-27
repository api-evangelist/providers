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
  href: https://artifacts.apis.io/plainsight-pro/llms/plainsight-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plainsight-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/plainsight-pro/hosts/plainsight-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plainsight-pro-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plainsight.pro/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.plainsight.pro/blog
- group: auth
  href: https://artifacts.apis.io/plainsight-pro/security/plainsight-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plainsight-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plainsight.pro/
coverage:
  checked: '2026-11-21'
  detail: No machine‑readable API specification was found; only HTML redirects (e.g., https://plainsight.pro/openapi.json → 301) were returned.
  evidence:
  - status: 301
    url: https://plainsight.pro/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Plainsight is a Belgian data, AI and software consultancy helping organisations turn data into actionable insights. Their services span data architecture, engineering, AI model development, and custom software solutions. The company emphasizes open knowledge sharing, transparent communication, and a holistic feedback culture. With a team of around 40 experts, Plainsight partners with clients to design, build, and scale data-driven products and AI applications.
image: https://www.plainsight.pro/images/og-default.png
layout: provider
modified: '2026-11-21'
name: Plainsight
nav: Providers
network: true
overview: 'Plainsight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Analytics, Custom Software, and Strategy.


  Plainsight''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plainsight Domain Security
  slug: plainsight-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plainsight-pro
tags:
- Data Analytics
- Custom Software
- Strategy
website: https://plainsight.pro/
---
