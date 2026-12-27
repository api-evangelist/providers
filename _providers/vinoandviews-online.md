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
  href: https://artifacts.apis.io/vinoandviews-online/llms/vinoandviews-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vinoandviews-online-llms.txt
- group: other
  href: https://artifacts.apis.io/vinoandviews-online/hosts/vinoandviews-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vinoandviews-online-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vinoandviews-online/security/vinoandviews-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinoandviews-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vinoandviews.online/
- group: docs
  title: ''
  type: Documentation
  url: https://api.vinoandviews.online/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.vinoandviews.online/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vinoandviews.online/privacy.html
coverage:
  checked: '2026-11-28'
  detail: The site is a travel and lifestyle blog with no developer API documented.
  evidence:
  - status: 200
    url: https://www.vinoandviews.com
  reason: not-a-software-company
  state: none
created: '2026-11-27'
description: Vino & Views provides wallet‑enabled evidence services for decentralized finance agents. It offers free public reports on transaction claims, direct USDC payment links, and escrow pilots without requiring account or wallet connection. Users can request audit of agent IDs, inspect creator fees, token allowances, and receive on‑chain data backed answers. The platform emphasizes transparency, no hidden fees, and read‑only design for safe agent integration.
layout: provider
modified: '2026-11-27'
name: Vino & Views
nav: Providers
network: true
overview: 'Vino & Views is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, DeFi, Evidence, and Wallets.


  Vino & Views'' developer surface includes documentation, API reference, and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 19.5
      score: 4.7
      weight: 0.15
    base: 9.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vino & Views Domain Security
  slug: vinoandviews-online-domain-security
  summary_line: no transport/DNS hardening detected
slug: vinoandviews-online
tags:
- Finance
- DeFi
- Evidence
- Wallets
website: https://vinoandviews.online/
---
