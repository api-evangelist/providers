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
  href: https://artifacts.apis.io/cambridgeblockchain-org/hosts/cambridgeblockchain-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cambridgeblockchain-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/cambridgeblockchain-org/vendors/cambridgeblockchain-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cambridgeblockchain-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cambridgeblockchain-org/security/cambridgeblockchain-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cambridgeblockchain-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cambridgeblockchain.org/
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered despite probing known API hosts.
  evidence:
  - status: error
    url: https://api.cambridgeblockchain.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Cambridge Blockchain Society is a student‑run organization at the University of Cambridge, founded in 2018 to foster a thriving blockchain ecosystem. It offers education through courses, workshops, and hackathons, supports academic research, provides advisory services to companies on legal, technical and business aspects, and encourages entrepreneurship via competitions and startup incubation. The society connects students, researchers, investors and industry partners to accelerate blockchain innovation and adoption.
layout: provider
modified: '2026-10-28'
name: Cambridge Blockchain
nav: Providers
network: true
overview: Cambridge Blockchain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Society, Blockchain, Education, Research, and Community.
random_paper: 17
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.76
      facet: regulatory
      mean: 18.4
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cambridgeblockchain-org/cambridgeblockchain-org-2026-11-03T123051.png
security:
- kind: domain-security
  name: Cambridge Blockchain Domain Security
  slug: cambridgeblockchain-org-domain-security
  summary_line: TLSv1.3
slug: cambridgeblockchain-org
tags:
- Society
- Blockchain
- Education
- Research
- Community
website: https://cambridgeblockchain.org/
---
