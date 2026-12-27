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
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mujin-co/llms/mujin-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mujin-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/mujin-co/well-known/mujin-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mujin-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/mujin-co/hosts/mujin-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mujin-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/mujin-co/vendors/mujin-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mujin-co-vendors.yml
- group: build
  href: https://artifacts.apis.io/mujin-co/packages/mujin-co-packages.yml
  title: ''
  type: SDKs
  url: packages/mujin-co-packages.yml
- group: build
  href: https://artifacts.apis.io/mujin-co/packages/mujin-co-packages.yml
  title: ''
  type: Packages
  url: packages/mujin-co-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mujin.co.jp/privacypolicy/
- group: company
  title: ''
  type: Newsroom
  url: https://mujin.co.jp/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mujin
- group: auth
  href: https://artifacts.apis.io/mujin-co/security/mujin-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mujin-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mujin.co.jp
coverage:
  checked: '2026-12-14'
  detail: The portal site returns HTML with a JavaScript loading screen and no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://portal.mujin.co.jp/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Mujin Co (株式会社Mujin) is a Japanese company that develops and provides industrial robot automation solutions, leveraging AI and cloud technologies to enable flexible, high‑precision manufacturing and logistics operations. The company’s platform integrates robot control, motion planning, and task orchestration to help manufacturers increase productivity and reduce costs.
layout: provider
modified: '2026-12-14'
name: Mujin Co
nav: Providers
network: true
overview: Mujin Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automation, Artificial Intelligence, and Manufacturing.
random_paper: 2
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 15.1
      score: 12.5
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mujin Co Domain Security
  slug: mujin-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mujin-co
tags:
- Company
- Robotics
- Automation
- Artificial Intelligence
- Manufacturing
website: https://mujin.co.jp
---
