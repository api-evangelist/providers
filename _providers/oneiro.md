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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/oneiro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/oneiro/llms/oneiro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneiro-llms.txt
- group: other
  href: https://artifacts.apis.io/oneiro/hosts/oneiro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneiro-hosts.yml
- group: other
  href: https://artifacts.apis.io/oneiro/vendors/oneiro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oneiro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oneiro/security/oneiro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneiro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneiro.io
coverage:
  checked: '2026-12-17'
  detail: Provider site https://oneiro.io returns HTML but no OpenAPI, AsyncAPI, GraphQL, or other spec URLs were found.
  evidence:
  - status: 200
    url: https://oneiro.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Oneiro is a blockchain engineering firm that designs, builds, and operates layer‑2 networks and on‑chain identity solutions. It created the Revolution Network, a ZK rollup on Ethereum, and runs its production infrastructure. The company also powers Amplify Digital products such as Amped.bio, enabling creators to monetize via USDC payments. Oneiro focuses on digital ownership, compliance‑by‑design, and scalable decentralized finance applications.
image: https://oneiro.io/og.png
layout: provider
modified: '2026-12-17'
name: Oneiro
nav: Providers
network: true
overview: Oneiro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain Engineering, Layer 2, On-chain Identity, Payments, and Tokenization.
random_paper: 12
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.03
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
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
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
  name: Oneiro Domain Security
  slug: oneiro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oneiro
tags:
- Blockchain Engineering
- Layer 2
- On-chain Identity
- Payments
- Tokenization
- Protocol Infrastructure
website: https://oneiro.io
---
