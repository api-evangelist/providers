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
  href: https://artifacts.apis.io/trivascular/well-known/trivascular-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trivascular-well-known.yml
- group: other
  href: https://artifacts.apis.io/trivascular/hosts/trivascular-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trivascular-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://rheveramed.com/about-us/news/
- group: auth
  href: https://artifacts.apis.io/trivascular/security/trivascular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trivascular-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rheveramed.com
coverage:
  checked: '2026-12-25'
  detail: The company provides medical devices and has no public developer API.
  evidence:
  - status: 200
    url: https://rheveramed.com
  reason: not-a-software-company
  state: none
created: '2026-12-25'
description: Trivascular, now operating under the brand Rhevera Medical, provides endovascular therapeutic devices and solutions for peripheral artery disease. The company, formerly Endologix, focuses on innovative systems such as Pounce, DETOUR, and ALTO, delivering minimally invasive treatments across the United States and Europe. Their portfolio includes a range of vascular implants, procedural training, and clinical evidence resources, supporting physicians in delivering advanced care.
image: https://rheveramed.com/wp-content/uploads/2026/09/rhevera-home-pounce-scene.png
layout: provider
modified: '2026-12-25'
name: Trivascular
nav: Providers
network: true
overview: Trivascular is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vascular, Endovascular, Peripheral, Aortic, and Thrombectomy.
random_paper: 0
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trivascular Domain Security
  slug: trivascular-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trivascular
tags:
- Vascular
- Endovascular
- Peripheral
- Aortic
- Thrombectomy
- Stent Graft
- aaa
website: https://rheveramed.com
---
