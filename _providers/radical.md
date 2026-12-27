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
  href: https://artifacts.apis.io/radical/hosts/radical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/radical-hosts.yml
- group: auth
  href: https://artifacts.apis.io/radical/security/radical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.radicalaero.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.radicalaero.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.radicalaero.com/careers
- group: company
  title: ''
  type: About
  url: https://www.radicalaero.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/radicalaero/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC2aAxbCt5rMwJKxfOvKBebA
- group: other
  title: ''
  type: X
  url: https://x.com/radicalaero
coverage:
  checked: '2026-12-23'
  detail: radicalaero.com presents Radical as a builder of solar-powered stratospheric aircraft (StratoSats, the Evenstar prototype); its site links only Evenstar, About, Careers and Newsroom pages, serves no llms.txt, docs or developer host, api.radicalaero.com does not resolve, and its GitHub org (Radical Aeronautics) has no public repositories.
  evidence:
  - status: 200
    url: https://www.radicalaero.com/
  - status: 200
    url: https://www.radicalaero.com/about
  - status: 404
    url: https://www.radicalaero.com/llms.txt
  - status: unresolved
    url: https://api.radicalaero.com/
  - status: 200
    url: https://api.github.com/orgs/radicalaero
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: 'Radical (Radical Aeronautics) is a Y Combinator-backed aerospace company that builds StratoSats: autonomous, solar-powered aircraft that fly continuously in the stratosphere at around 65,000 ft for months without landing. Its full-scale prototype, Evenstar, targets connectivity and observation missions such as ultra-high resolution imagery, maritime domain awareness, wildfire detection, 5G direct-to-device connectivity, search and rescue and resilient positioning, navigation and timing. Radical sells aircraft and stratospheric infrastructure, not software, and publishes no public API or developer program.'
layout: provider
modified: '2026-12-23'
name: Radical
nav: Providers
network: true
overview: 'Radical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Stratosphere, Drones, and Solar Aircraft.


  Radical''s developer surface includes YouTube channel and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Radical Domain Security
  slug: radical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: radical
tags:
- Company
- Aerospace
- Stratosphere
- Drones
- Solar Aircraft
- Earth Observation
- Connectivity
website: https://www.radicalaero.com/
---
