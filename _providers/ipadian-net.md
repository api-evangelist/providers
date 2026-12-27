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
  href: https://artifacts.apis.io/ipadian-net/hosts/ipadian-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipadian-net-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://ipadian.net/support/
- group: auth
  href: https://artifacts.apis.io/ipadian-net/security/ipadian-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipadian-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipadian.net/
coverage:
  checked: '2026-11-12'
  detail: No public API documentation or machine‑readable contract was found on the company's website or API host.
  evidence:
  - status: 200
    url: https://ipadian.net/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: iPadian provides an iPad‑style simulator for Windows PC and macOS, offering a curated app store, games, and customizable widgets. Users can run iPad‑like interfaces, switch between iPhone, iPad, and Duo views, and purchase the software for a one‑time fee with a 30‑day money‑back guarantee. The product is marketed as an independent simulator, not affiliated with Apple, and includes support, refund policy, and multilingual documentation.
image: https://ipadian.net/assets/ipadian-electron-home.jpg
layout: provider
modified: '2026-11-12'
name: iPadian
nav: Providers
network: true
overview: 'iPadian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Simulator, Windows, and macOS.


  iPadian''s developer surface includes support and 3 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipadian-net/ipadian-net-2026-12-08T221343.png
security:
- kind: domain-security
  name: iPadian Domain Security
  slug: ipadian-net-domain-security
  summary_line: TLSv1.3
slug: ipadian-net
tags:
- Company
- Software
- Simulator
- Windows
- macOS
website: https://ipadian.net/
---
