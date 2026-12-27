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
  href: https://artifacts.apis.io/blockscope/hosts/blockscope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blockscope-hosts.yml
- group: other
  href: https://artifacts.apis.io/blockscope/vendors/blockscope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blockscope-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blockscope/security/blockscope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockscope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blockscope.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.blockscope.co/docs
coverage:
  checked: '2026-12-11'
  detail: Home page returns a JavaScript shell with no machine‑readable documentation
  evidence:
  - status: 200
    url: https://www.blockscope.co/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Blockscope is a Web3 data analytics platform that provides developers and enterprises with on‑chain data, analytics tools, and APIs to query blockchain activity, token metrics, and smart‑contract events. The service offers real‑time and historical data across multiple networks, enabling applications in finance, gaming, and compliance to build insights and products powered by blockchain information.
layout: provider
modified: '2026-12-10'
name: Blockscope
nav: Providers
network: true
overview: 'Blockscope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Web3, Data Analytics, Blockchain, and Platform.


  Blockscope''s developer surface includes documentation and 4 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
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
security:
- kind: domain-security
  name: Blockscope Domain Security
  slug: blockscope-domain-security
  summary_line: TLSv1.3 · HSTS
slug: blockscope
tags:
- Web3
- Data Analytics
- Blockchain
- Platform
website: https://www.blockscope.co/
---
