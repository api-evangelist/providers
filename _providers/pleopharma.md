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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pleopharma/llms/pleopharma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pleopharma-llms.txt
- group: agent
  href: https://artifacts.apis.io/pleopharma/well-known/pleopharma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pleopharma-well-known.yml
- group: other
  href: https://artifacts.apis.io/pleopharma/hosts/pleopharma-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pleopharma-hosts.yml
- group: other
  href: https://artifacts.apis.io/pleopharma/vendors/pleopharma-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pleopharma-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.pleopharma.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.pleopharma.com/management
- group: auth
  href: https://artifacts.apis.io/pleopharma/security/pleopharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pleopharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pleopharma.com
- group: company
  title: ''
  type: About
  url: https://www.pleopharma.com/about
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://www.pleopharma.com/mcp
  - status: 200
    url: https://www.pleopharma.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: PleoPharma, Inc. is a pharmaceutical company founded in 2019 to develop treatments for cannabis use disorder and withdrawal syndrome. It focuses on novel FDA‑approved medications for substance‑use disorders, with a lead program that has completed Phase 2 trials. The company aims to address unmet medical needs in the CNS and substance‑abuse space.
image: https://static.wixstatic.com/media/af82c6_477373693897462da78c0bad560fb6fa%7Emv2.png/v1/fit/w_2500,h_1330,al_c/af82c6_477373693897462da78c0bad560fb6fa%7Emv2.png
layout: provider
modified: '2026-12-19'
name: Pleopharma
nav: Providers
network: true
overview: Pleopharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, CNS, Substance Use Disorder, Clinical Trials, and Biotechnology.
random_paper: 25
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.23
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
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pleopharma Domain Security
  slug: pleopharma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pleopharma
tags:
- Pharmaceuticals
- CNS
- Substance Use Disorder
- Clinical Trials
- Biotechnology
website: https://www.pleopharma.com
---
