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
  href: https://artifacts.apis.io/torder/hosts/torder-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/torder-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.torder.com/
- group: auth
  href: https://artifacts.apis.io/torder/security/torder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.torder.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://manual.torder.com/mcp
  - status: 200
    url: https://www.torder.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Torder (주 티오더) provides a cloud‑based restaurant management platform that offers AI‑driven ordering, table‑side payment, multi‑order handling, serving‑robot integration, CCTV security, and a suite of tools for franchisees and independent merchants. The service supports a wide range of business types, from cafés and restaurants to hotels and golf practice centers, and operates in Korean and English. It emphasizes 24/7 customer support, automated POS integration with over 30 providers, and transparent pricing without hidden transaction fees.
image: https://kr.prd.image.homepage.torder.com/seo/142094fe-0513-428b-ab13-3cb5cc742559.png
layout: provider
modified: '2026-12-23'
name: Torder
nav: Providers
network: true
overview: 'Torder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Torder''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Torder Domain Security
  slug: torder-domain-security
  summary_line: TLSv1.3 · DMARC
slug: torder
tags:
- Company
website: https://www.torder.com
---
