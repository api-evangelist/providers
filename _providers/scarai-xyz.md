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
api_count: 1
apis:
- description: API reference for SCAR AI receipt verification and repair operations.
  name: SCAR AI Receipts API
  slug: scar-ai-receipts-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/scarai-xyz/hosts/scarai-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scarai-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/scarai-xyz/vendors/scarai-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scarai-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scarai-xyz/security/scarai-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scarai-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scarai.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://scarai.xyz/method/
- group: docs
  title: ''
  type: APIReference
  url: https://scarai.xyz/revisions/
- group: start
  title: ''
  type: GettingStarted
  url: https://scarai.xyz/cases/
- group: company
  title: ''
  type: Blog
  url: https://scarai.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scarai-xyz
- group: operate
  title: ''
  type: Support
  url: https://scarai.xyz/
coverage:
  checked: '2026-11-23'
  detail: The API reference page is HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://scarai.xyz/receipts/ngp/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: SCAR AI provides a verification layer for machine‑written smart‑contract code. It forks the blockchain one block before a real exploit, replays the attack against a proposed fix, and returns an execution‑verified verdict with receipts indicating whether the fix is solved, not solved, or inconclusive. The platform aims to help protocol teams, audit firms, and bounty platforms quickly assess security fixes for smart contracts.
image: https://scarai.xyz/og.png
layout: provider
modified: '2026-11-23'
name: SCAR AI
nav: Providers
network: true
overview: 'SCAR AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Blockchain, Smart Contracts, and Verification.


  SCAR AI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, and 5 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 13.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SCAR AI Domain Security
  slug: scarai-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scarai-xyz
tags:
- Artificial Intelligence
- Security
- Blockchain
- Smart Contracts
- Verification
website: https://scarai.xyz/
---
