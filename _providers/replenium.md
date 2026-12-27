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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/replenium/llms/replenium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replenium-llms.txt
- group: agent
  href: https://artifacts.apis.io/replenium/well-known/replenium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replenium-well-known.yml
- group: other
  href: https://artifacts.apis.io/replenium/hosts/replenium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/replenium-hosts.yml
- group: other
  href: https://artifacts.apis.io/replenium/vendors/replenium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/replenium-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.replenium.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.replenium.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.replenium.com/privacy-1
- group: company
  title: ''
  type: Blog
  url: https://www.replenium.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replenium
- group: auth
  href: https://artifacts.apis.io/replenium/security/replenium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replenium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.replenium.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.replenium.com/mcp
  - status: 200
    url: https://www.replenium.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Replenium delivers a turnkey auto-replenishment platform leveraging agentic AI to drive product purchases, smart order recommendations, and long-term customer retention for retailers and brands. The platform enables product discovery through a machine‑learning recommendation engine and suggests replenishment schedules based on historical usage. Replenishments can be standalone, added to shopping baskets, or comprise full baskets, with options for store pickup, local delivery, or parcel carrier shipping. Replenium’s solution automates routine shopping tasks and enhances basket size and repeat purchases via AI‑driven insights.
image: https://static.wixstatic.com/media/20cce1_a968cced840346449cacbef5349b0dd9~mv2.png/v1/fill/w_1028,h_992,al_c/20cce1_a968cced840346449cacbef5349b0dd9~mv2.png
layout: provider
modified: '2026-12-20'
name: Replenium
nav: Providers
network: true
overview: 'Replenium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Auto-Replenishment, E-Commerce, Retail Technology, Brand Marketing, and Customer Loyalty.


  Replenium''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 19.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Replenium Domain Security
  slug: replenium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: replenium
tags:
- Auto-Replenishment
- E-Commerce
- Retail Technology
- Brand Marketing
- Customer Loyalty
website: https://www.replenium.com
---
