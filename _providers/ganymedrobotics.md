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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ganymedrobotics/llms/ganymedrobotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ganymedrobotics-llms.txt
- group: agent
  href: https://artifacts.apis.io/ganymedrobotics/well-known/ganymedrobotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ganymedrobotics-well-known.yml
- group: other
  href: https://artifacts.apis.io/ganymedrobotics/hosts/ganymedrobotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ganymedrobotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/ganymedrobotics/vendors/ganymedrobotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ganymedrobotics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ganymedrobotics.com/news
- group: auth
  href: https://artifacts.apis.io/ganymedrobotics/security/ganymedrobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ganymedrobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ganymedrobotics.com
coverage:
  checked: '2026-12-02'
  detail: The provider’s website offers no public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications despite having a news and legal pages.
  evidence:
  - status: 0
    url: https://api.ganymedrobotics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Ganymed Robotics, founded in 2018, develops advanced surgical robotics for orthopaedic joint replacement. Working with leading surgeons, they create co‑manipulated, sensor‑rich robotic platforms that aim to improve patient outcomes, reduce invasiveness, and enhance surgeon efficiency in knee and hip procedures. The company collaborates with investors and partners across Europe and the US to bring innovative, cost‑effective solutions to the orthopaedic market.
image: https://static.wixstatic.com/media/ddcb65_cb86a6a3ce37470787d450dcc4a03a18~mv2.png/v1/fill/w_2500,h_1362,al_c/ddcb65_cb86a6a3ce37470787d450dcc4a03a18~mv2.png
layout: provider
modified: '2026-12-02'
name: Ganymedrobotics
nav: Providers
network: true
overview: Ganymedrobotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Orthopedics, Surgical, Medical Devices, and Innovation.
random_paper: 10
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ganymedrobotics/ganymedrobotics-2026-12-08T211408.png
security:
- kind: domain-security
  name: Ganymedrobotics Domain Security
  slug: ganymedrobotics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ganymedrobotics
tags:
- Robotics
- Orthopedics
- Surgical
- Medical Devices
- Innovation
website: https://www.ganymedrobotics.com
---
