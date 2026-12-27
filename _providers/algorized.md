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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/algorized/llms/algorized-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algorized-llms.txt
- group: other
  href: https://artifacts.apis.io/algorized/hosts/algorized-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algorized-hosts.yml
- group: other
  href: https://artifacts.apis.io/algorized/vendors/algorized-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algorized-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.algorized.com/news
- group: auth
  href: https://artifacts.apis.io/algorized/security/algorized-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algorized-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.algorized.com
coverage:
  checked: '2026-10-05'
  detail: The company website provides no developer documentation or API reference.
  evidence:
  - status: 200
    url: https://www.algorized.com
  reason: no-developer-program
  state: none
created: '2026-09-24'
description: Algorized develops edge-native nervous system technologies for physical AI, creating sensing and perception solutions that protect life by detecting human presence, tracking, positioning, and vital signs even through obstacles. Their sustainable, unobtrusive edge‑AI models integrate seamlessly with people, places, and sensors across robotics, industrial, and safety applications, aiming to reduce risk and enhance wellbeing.
image: https://static.wixstatic.com/media/4c9199_9c103d27490e43e2b0170511a37e8526%7Emv2.png/v1/fit/w_2500,h_1330,al_c/4c9199_9c103d27490e43e2b0170511a37e8526%7Emv2.png
layout: provider
modified: '2026-09-24'
name: Algorized
nav: Providers
network: true
overview: Algorized is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Edge Computing, Robotics, and Safety.
random_paper: 1
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.76
  coverage:
    artifact_dirs: 9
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
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/algorized/algorized-2026-11-03T120619.png
security:
- kind: domain-security
  name: Algorized Domain Security
  slug: algorized-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: algorized
tags:
- Company
- Artificial Intelligence
- Edge Computing
- Robotics
- Safety
website: https://www.algorized.com
---
