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
  href: https://artifacts.apis.io/thetrustlayer-xyz/hosts/thetrustlayer-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thetrustlayer-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/thetrustlayer-xyz/vendors/thetrustlayer-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thetrustlayer-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thetrustlayer-xyz/security/thetrustlayer-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thetrustlayer-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thetrustlayer.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thetrustlayer.xyz/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.thetrustlayer.xyz/docs
- group: other
  title: ''
  type: Playground
  url: https://www.thetrustlayer.xyz/playground
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are served as a JavaScript‑rendered Next.js site, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://www.thetrustlayer.xyz/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TrustLayer provides reputation intelligence and trust scoring for autonomous agents across multiple blockchain networks. It offers a single API endpoint that returns a composite trust score, risk level, sybil risk, and recommended exposure limits for any ERC‑8004 agent. The service includes free demo access, micropayment‑required production calls, and detailed analytics such as confidence scores and reviewer weighting. TrustLayer aims to help developers and platforms automatically assess the trustworthiness of agents before financial transactions, reducing fraud and Sybil attacks in the decentralized economy.
layout: provider
modified: '2026-11-26'
name: TrustLayer
nav: Providers
network: true
overview: 'TrustLayer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Trust, Reputation, and Decentralized.


  TrustLayer''s developer surface includes documentation, API reference, and 5 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 23.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrustLayer Domain Security
  slug: thetrustlayer-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thetrustlayer-xyz
tags:
- Blockchain
- Trust
- Reputation
- Decentralized
website: https://www.thetrustlayer.xyz/
---
