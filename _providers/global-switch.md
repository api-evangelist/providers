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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/global-switch/llms/global-switch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/global-switch-llms.txt
- group: agent
  href: https://artifacts.apis.io/global-switch/well-known/global-switch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/global-switch-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.globalswitch.com/our-offer/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.globalswitch.com/policies/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/global-switch/security/global-switch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/global-switch-domain-security.yml
- group: other
  href: https://artifacts.apis.io/global-switch/hosts/global-switch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/global-switch-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.globalswitch.com
- group: other
  title: ''
  type: x-coverage
  url: https://www.globalswitch.com
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract discovered at the API host.
  evidence:
  - status: 0
    url: https://api.globalswitch.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Global Switch operates carrier‑ and cloud‑neutral data centres in Tier‑1 cities across Europe and Asia‑Pacific, offering secure, scalable infrastructure and flexible colocation services. The company provides resilient power, dense connectivity to major carriers, cloud providers and internet exchanges, and a full suite of liquid‑cooling options for high‑density AI and high‑performance workloads. Its facilities serve global organisations that require mission‑critical, high‑availability environments.
image: https://gswitch-cdn.com/wp-content/uploads/2026/02/06115544/3a28568b6d378445ca877c429a60aba17ddfec33.jpg
layout: provider
modified: '2026-12-02'
name: Global Switch
nav: Providers
network: true
overview: Global Switch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Centres, Colocation, Liquid Cooling, Connectivity, and Cloud Neutral.
random_paper: 8
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 9.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.6
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Global Switch Domain Security
  slug: global-switch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: global-switch
tags:
- Data Centres
- Colocation
- Liquid Cooling
- Connectivity
- Cloud Neutral
- Infrastructure
website: https://www.globalswitch.com
---
