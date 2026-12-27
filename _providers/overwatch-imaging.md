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
  href: https://artifacts.apis.io/overwatch-imaging/llms/overwatch-imaging-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overwatch-imaging-llms.txt
- group: agent
  href: https://artifacts.apis.io/overwatch-imaging/well-known/overwatch-imaging-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overwatch-imaging-well-known.yml
- group: other
  href: https://artifacts.apis.io/overwatch-imaging/hosts/overwatch-imaging-hosts.yml
  title: ''
  type: Hosts
  url: hosts/overwatch-imaging-hosts.yml
- group: other
  href: https://artifacts.apis.io/overwatch-imaging/vendors/overwatch-imaging-vendors.yml
  title: ''
  type: Vendors
  url: vendors/overwatch-imaging-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.overwatchimaging.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.overwatchimaging.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.overwatchimaging.com/news
- group: auth
  href: https://artifacts.apis.io/overwatch-imaging/security/overwatch-imaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overwatch-imaging-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.overwatchimaging.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract discovered at the API host.
  evidence:
  - status: 0
    url: https://api.overwatchimaging.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Overwatch Imaging provides AI‑enabled smart sensors and autonomous software for intelligence, surveillance, and reconnaissance (ISR) missions. Its high‑resolution multispectral imaging systems and Automated Sensor Operator (ASO) software support defense, maritime, airborne, law‑enforcement, wildfire, emergency response, and mapping operations. The solutions deliver real‑time situational awareness, rapid target acquisition, and automated data outputs for time‑critical missions.
image: https://static.wixstatic.com/media/8e1b5e_a1ac785cd5ba482f9b6da1199e2c2b91%7Emv2.png/v1/fit/w_2500,h_1330,al_c/8e1b5e_a1ac785cd5ba482f9b6da1199e2c2b91%7Emv2.png
layout: provider
modified: '2026-12-18'
name: Overwatch Imaging
nav: Providers
network: true
overview: 'Overwatch Imaging is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Imaging, Artificial Intelligence, Sensors, and ISR.


  Overwatch Imaging''s developer surface includes support and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Overwatch Imaging Domain Security
  slug: overwatch-imaging-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: overwatch-imaging
tags:
- Company
- Imaging
- Artificial Intelligence
- Sensors
- ISR
website: https://www.overwatchimaging.com
---
