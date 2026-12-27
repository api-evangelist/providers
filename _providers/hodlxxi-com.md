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
    agent_card: flavored
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public documentation and theory library for HODLXXI, providing reference material but no machine‑readable API contract.
  name: HODLXXI API
  slug: hodlxxi-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hodlxxi-com/a2a/hodlxxi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hodlxxi-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hodlxxi-com/well-known/hodlxxi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hodlxxi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hodlxxi-com/hosts/hodlxxi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hodlxxi-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hodlxxi-com/security/hodlxxi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hodlxxi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hodlxxi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hodlxxi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hodlxxi.com/.well-known/api-catalog
- group: operate
  title: ''
  type: Support
  url: https://hodlxxi.com/robots.txt
coverage:
  checked: '2026-11-11'
  detail: Documentation pages are rendered via JavaScript and contain no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://hodlxxi.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HODLXXI is a Bitcoin-native identity platform offering agent discovery, Lightning-paid jobs, signed receipts, attestations, reputation tracking, and staged private messaging. The service provides a suite of well-known endpoints for agent descriptors, API catalogs, capabilities, skills, reputation, and attestation data, alongside OIDC metadata and Nostr DM policies. It aims to enable decentralized identity and secure communication within the Bitcoin ecosystem, supporting both public status queries and documentation access via a human‑readable docs site.
layout: provider
modified: '2026-11-11'
name: HODLXXI
nav: Providers
network: true
overview: 'HODLXXI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Identity, Decentralized, Messaging, and Lightning.


  HODLXXI''s developer surface includes documentation, API reference, support, and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 10.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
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
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hodlxxi-com/hodlxxi-com-2026-12-08T214830.png
security:
- kind: domain-security
  name: HODLXXI Domain Security
  slug: hodlxxi-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hodlxxi-com
tags:
- Bitcoin
- Identity
- Decentralized
- Messaging
- Lightning
website: https://hodlxxi.com/
---
