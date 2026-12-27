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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/basemarkltd/hosts/basemarkltd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/basemarkltd-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.basemark.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.basemark.com/news/
- group: auth
  href: https://artifacts.apis.io/basemarkltd/security/basemarkltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basemarkltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.basemark.com
coverage:
  checked: '2026-12-23'
  detail: The Basemark website provides HTML documentation but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://www.basemark.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Basemark Ltd develops augmented reality (AR) and human‑machine interface (HMI) platforms for mission‑critical environments. The company provides software tools such as Rocksolid, Rocksolid Studio, and BATS to enable real‑time data visualization and situational awareness in automotive, defense, and AR glasses applications. Their solutions focus on reliability, performance, and safety in demanding conditions, serving customers in automotive, defense, and industrial sectors.
image: https://framerusercontent.com/assets/3kpBslOYIjEqhYTxDZan8gzNLiU.png
layout: provider
modified: '2026-09-27'
name: Basemark Ltd
nav: Providers
network: true
overview: Basemark Ltd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Augmented Reality, HMI, Automotive, and Defense.
random_paper: 2
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.7
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 1.6
  provenance: null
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
screenshot: https://apis.io/screenshots/basemarkltd/basemarkltd-2026-10-11T101610.png
security:
- kind: domain-security
  name: Basemark Ltd Domain Security
  slug: basemarkltd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: basemarkltd
tags:
- Company
- Augmented Reality
- HMI
- Automotive
- Defense
website: https://www.basemark.com
---
