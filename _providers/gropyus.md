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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is available at the developer portal but no machine‑readable contract was found.
  name: Gropyus API
  slug: gropyus-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gropyus/llms/gropyus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gropyus-llms.txt
- group: agent
  href: https://artifacts.apis.io/gropyus/well-known/gropyus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gropyus-well-known.yml
- group: other
  href: https://artifacts.apis.io/gropyus/hosts/gropyus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gropyus-hosts.yml
- group: other
  href: https://artifacts.apis.io/gropyus/vendors/gropyus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gropyus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gropyus.com/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://support.gropyus.com/hc/de
- group: company
  title: ''
  type: Newsroom
  url: https://www.gropyus.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://dev.gropyus.com/
- group: auth
  href: https://artifacts.apis.io/gropyus/security/gropyus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gropyus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gropyus.com
coverage:
  checked: '2026-12-03'
  detail: The developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://dev.gropyus.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GROPYUS is a sustainable construction company specializing in modular building solutions. Based in Germany, they develop and deliver prefabricated, wood‑based multi‑family housing projects using automated, high‑speed production lines. Their approach combines digital planning, robotic manufacturing, and a building operating system to provide cost‑controlled, resilient, and environmentally friendly homes for generations.
image: https://static.wixstatic.com/media/507814_ee4eab0d5fd14c80b5adcf07c57fcaae%7Emv2.png/v1/fit/w_2500,h_1330,al_c/507814_ee4eab0d5fd14c80b5adcf07c57fcaae%7Emv2.png
layout: provider
modified: '2026-12-02'
name: Gropyus
nav: Providers
network: true
overview: 'Gropyus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Modular, Sustainable, Wood, and Germany.


  Gropyus'' developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gropyus/gropyus-2026-12-08T213413.png
security:
- kind: domain-security
  name: Gropyus Domain Security
  slug: gropyus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gropyus
tags:
- Construction
- Modular
- Sustainable
- Wood
- Germany
website: https://www.gropyus.com
---
