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
- group: agent
  href: https://artifacts.apis.io/kaalshodh-com/llms/kaalshodh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaalshodh-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kaalshodh-com/hosts/kaalshodh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaalshodh-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaalshodh-com/vendors/kaalshodh-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaalshodh-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaalshodh.com/privacy
- group: auth
  href: https://artifacts.apis.io/kaalshodh-com/security/kaalshodh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaalshodh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaalshodh.com/
coverage:
  checked: '2026-11-13'
  detail: Attempts to fetch OpenAPI specs at https://kaalshodh.com/openapi.json and https://api.kaalshodh.com/openapi.json returned 404.
  evidence:
  - status: 404
    url: https://kaalshodh.com/openapi.json
  - status: 0
    url: https://api.kaalshodh.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kaalshodh is an independent research and development studio focused on high‑performance software, precision algorithms, and immersive hardware integrations for computational astronomy. It builds APIs and tools for celestial mechanics, immersive observatory systems, AI‑driven astronomical models, and public outreach, aiming to bring astronomy research and visualization to everyone.
layout: provider
modified: '2026-11-13'
name: Kaalshodh
nav: Providers
network: true
overview: Kaalshodh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Astronomy, Software, Artificial Intelligence, and Research.
random_paper: 27
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaalshodh-com/kaalshodh-com-2026-12-08T222300.png
security:
- kind: domain-security
  name: Kaalshodh Domain Security
  slug: kaalshodh-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kaalshodh-com
tags:
- Company
- Astronomy
- Software
- Artificial Intelligence
- Research
website: https://kaalshodh.com/
---
