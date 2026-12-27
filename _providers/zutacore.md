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
- group: other
  href: https://artifacts.apis.io/zutacore/hosts/zutacore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zutacore-hosts.yml
- group: other
  href: https://artifacts.apis.io/zutacore/vendors/zutacore-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zutacore-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zutacore.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.zutacore.com/zutacore-blog
- group: auth
  href: https://artifacts.apis.io/zutacore/security/zutacore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zutacore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zutacore.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://api.zutacore.com/mcp
  - status: 403
    url: https://zutacore.com/mcp
  - status: 403
    url: https://blog.zutacore.com/mcp
  - status: 403
    url: https://hello.zutacore.com/mcp
  - status: 200
    url: https://zutacore.com
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: ZutaCore is a global leader in waterless, direct‑to‑chip liquid cooling solutions for AI and high‑performance computing. The company provides patented two‑phase HyperCool technology that eliminates water use, reduces energy consumption by up to 82%, and enables higher compute density in data centers. Headquartered in San Jose with R&D in Israel and a presence across Europe and Asia, ZutaCore is committed to sustainable digital infrastructure and is a member of the Sustainable Digital Infrastructure Alliance.
image: https://zutacore.com/hubfs/ai.png
layout: provider
modified: '2026-12-25'
name: ZutaCore
nav: Providers
network: true
overview: 'ZutaCore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cooling, Liquid Cooling, AI Infrastructure, High Performance Computing, and Data Center.


  ZutaCore''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZutaCore Domain Security
  slug: zutacore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zutacore
tags:
- Cooling
- Liquid Cooling
- AI Infrastructure
- High Performance Computing
- Data Center
- Sustainable Computing
website: https://zutacore.com
---
